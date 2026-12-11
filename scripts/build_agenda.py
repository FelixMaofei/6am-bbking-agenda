#!/usr/bin/env python3
"""Validate 6AM BBKING agenda JSON and build one self-contained A4 HTML file."""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
from collections import Counter
from copy import deepcopy
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any


SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATE = SKILL_ROOT / "assets" / "agenda-template.html"
DEFAULT_LOGO = SKILL_ROOT / "assets" / "touma-toastmasters-globe-logo-color.png"

UNRESOLVED = {
    "",
    "tbd",
    "todo",
    "pending",
    "?",
    "？",
    "🌺",
    "待定",
    "待确认",
    "招募中",
}

WEEKDAYS = {
    "mon": 0,
    "monday": 0,
    "tue": 1,
    "tues": 1,
    "tuesday": 1,
    "wed": 2,
    "wednesday": 2,
    "thu": 3,
    "thur": 3,
    "thurs": 3,
    "thursday": 3,
    "fri": 4,
    "friday": 4,
    "sat": 5,
    "saturday": 5,
    "sun": 6,
    "sunday": 6,
}

WEEKDAY_LABELS = ["Mon.", "Tue.", "Wed.", "Thu.", "Fri.", "Sat.", "Sun."]

EXPECTED_TIMER_VALUES = {
    "green": ["1 min left", "2 min left", "5 min left"],
    "yellow": ["30 sec left", "1 min left", "2 min left"],
    "red": ["time is up", "time is up", "time is up"],
    "bell": ["+15 sec", "+30 sec", "+30 sec"],
}


def deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    result = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = deepcopy(value)
    return result


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"JSON root must be an object: {path}")
    return value


def parse_clock(value: str) -> datetime:
    match = re.fullmatch(r"\s*(\d{1,2}):(\d{2})\s*", value)
    if not match:
        raise ValueError(f"invalid clock time: {value!r}; use HH:MM")
    hour, minute = map(int, match.groups())
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(f"invalid clock time: {value!r}")
    return datetime(2000, 1, 1, hour, minute)


def parse_window(value: str) -> tuple[datetime, datetime]:
    parts = re.split(r"\s*[-–—]\s*", value.strip())
    if len(parts) != 2:
        raise ValueError(f"invalid meeting_time: {value!r}; use HH:MM-HH:MM")
    start = parse_clock(parts[0])
    end = parse_clock(parts[1])
    if end <= start:
        raise ValueError("meeting window must end after it starts on the same day")
    return start, end


def normalize_weekday(value: str) -> int | None:
    token = re.sub(r"[^a-z]", "", value.lower())
    return WEEKDAYS.get(token)


def is_unresolved(value: Any) -> bool:
    if value is None:
        return True
    text = str(value).strip()
    if text.lower() in UNRESOLVED or text in UNRESOLVED:
        return True
    return "{{" in text or "}}" in text


def normalize_timer_value(value: Any) -> str:
    text = str(value).strip().lower()
    replacements = {
        "minutes": "min",
        "minute": "min",
        "seconds": "sec",
        "second": "sec",
    }
    for source, target in replacements.items():
        text = re.sub(rf"\b{source}\b", target, text)
    return re.sub(r"\s+", " ", text)


def validate_timer_rules(timer_rules: Any) -> list[str]:
    if not isinstance(timer_rules, dict):
        return ["timer_rules must be an object"]

    errors: list[str] = []
    columns = timer_rules.get("columns")
    if not isinstance(columns, list) or len(columns) != 3:
        errors.append("timer_rules.columns must contain exactly three speech bands")

    rows = timer_rules.get("rows")
    if not isinstance(rows, list):
        return errors + ["timer_rules.rows must be an array"]

    seen: set[str] = set()
    for row_index, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            errors.append(f"timer_rules row {row_index} must be an object")
            continue
        signal_class = str(row.get("class", "")).strip().lower()
        signal_label = re.sub(r"\s+card$", "", str(row.get("signal", "")).strip().lower())
        key = signal_class or signal_label
        if key not in EXPECTED_TIMER_VALUES:
            errors.append(f"timer_rules row {row_index} has unsupported signal: {row.get('signal')!r}")
            continue
        if key in seen:
            errors.append(f"timer_rules contains duplicate {key} row")
        seen.add(key)

        values = row.get("values")
        if not isinstance(values, list) or len(values) != 3:
            errors.append(f"timer_rules {key} row must contain exactly three values")
            continue
        normalized = [normalize_timer_value(value) for value in values]
        if normalized != EXPECTED_TIMER_VALUES[key]:
            errors.append(
                f"timer_rules {key} values must be {EXPECTED_TIMER_VALUES[key]!r}, not {normalized!r}"
            )

    for key in EXPECTED_TIMER_VALUES:
        if key not in seen:
            errors.append(f"timer_rules missing required {key} row")
    return errors


def data_uri(path: Path) -> str:
    suffix = path.suffix.lower()
    mime = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".svg": "image/svg+xml",
        ".webp": "image/webp",
    }.get(suffix)
    if not mime:
        raise ValueError(f"unsupported image type: {path}")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def resolve_local_image(value: Any, source_dir: Path, label: str) -> tuple[str, str | None]:
    """Return an embedded data URI or a validation error for a user-supplied image."""
    if is_unresolved(value):
        return "", None
    image_path = Path(str(value))
    if not image_path.is_absolute():
        image_path = source_dir / image_path
    if not image_path.is_file():
        return "", f"{label} does not exist: {image_path}"
    try:
        return data_uri(image_path), None
    except ValueError as exc:
        return "", str(exc)


def build_render_payload(normalized: dict[str, Any]) -> dict[str, Any]:
    """Allowlist only poster-rendered data so hidden notes cannot leak into shared HTML."""
    top_level_fields = {
        "club_name",
        "meeting_label",
        "meeting_format",
        "date",
        "weekday",
        "date_display",
        "meeting_time",
        "time_display",
        "timezone",
        "topic",
        "word_of_day",
        "meeting_manager",
        "organization_line",
        "mission",
        "values",
        "toastmasters_intro_en",
        "toastmasters_intro_zh",
        "global_website",
        "contact",
        "timer_rules",
        "show_officers",
        "officers",
        "pathways",
        "meeting_rules",
        "club_features",
        "footer_note",
        "computed",
    }
    payload = {key: deepcopy(normalized[key]) for key in top_level_fields if key in normalized}

    contact = payload.get("contact")
    if isinstance(contact, dict):
        payload["contact"] = {"label": str(contact.get("label", "")).strip()}

    render_assets = normalized.get("assets", {})
    payload["assets"] = {
        "logo_data_uri": str(render_assets.get("logo_data_uri", "")),
        "qr_data_uri": str(render_assets.get("qr_data_uri", "")),
    }

    render_sections: list[dict[str, Any]] = []
    for section in normalized.get("sections", []):
        if not isinstance(section, dict):
            continue
        rows: list[dict[str, Any]] = []
        for row in section.get("rows", []):
            if not isinstance(row, dict) or row.get("visible_on_poster") is False:
                continue
            rendered = {
                key: deepcopy(row[key])
                for key in ("start", "activity", "details", "duration", "role_taker")
                if key in row
            }
            rows.append(rendered)
        if rows:
            render_sections.append({"title": section.get("title", ""), "rows": rows})
    payload["sections"] = render_sections
    return payload


def validate_and_normalize(data: dict[str, Any], source_dir: Path) -> tuple[dict[str, Any], list[str]]:
    result = deepcopy(data)
    errors: list[str] = []

    required = [
        "club_name",
        "meeting_label",
        "meeting_format",
        "date",
        "weekday",
        "meeting_time",
        "topic",
        "word_of_day",
        "meeting_manager",
        "sections",
    ]
    for field in required:
        if field not in result or is_unresolved(result.get(field)):
            errors.append(f"missing or unresolved required field: {field}")

    parsed_date: datetime | None = None
    if not is_unresolved(result.get("date")):
        try:
            parsed_date = datetime.strptime(str(result["date"]), "%Y-%m-%d")
        except ValueError:
            errors.append(f"date must use YYYY-MM-DD: {result.get('date')!r}")

    if parsed_date and not is_unresolved(result.get("weekday")):
        supplied_weekday = normalize_weekday(str(result["weekday"]))
        if supplied_weekday is None:
            errors.append(f"unrecognized weekday: {result['weekday']!r}")
        elif supplied_weekday != parsed_date.weekday():
            errors.append(
                f"date/weekday mismatch: {result['date']} is "
                f"{WEEKDAY_LABELS[parsed_date.weekday()]}, not {result['weekday']}"
            )
        result["weekday"] = WEEKDAY_LABELS[parsed_date.weekday()]
        formatted = parsed_date.strftime("%b. %d, %Y").replace(" 0", " ")
        result.setdefault("date_display", f"{formatted} ({result['weekday']})")

    start: datetime | None = None
    declared_end: datetime | None = None
    if not is_unresolved(result.get("meeting_time")):
        try:
            start, declared_end = parse_window(str(result["meeting_time"]))
        except ValueError as exc:
            errors.append(str(exc))

    sections = result.get("sections")
    if not isinstance(sections, list) or not sections:
        errors.append("sections must be a non-empty array")
        sections = []

    cursor = start
    row_count = 0
    poster_row_count = 0
    hidden_row_count = 0
    role_owners: dict[str, str] = {}
    speech_indexes: list[int] = []
    required_speech_indexes: list[int] = []
    evaluation_indexes: list[int] = []
    seen_section_titles: set[str] = set()

    for section_index, section in enumerate(sections, start=1):
        if not isinstance(section, dict):
            errors.append(f"section {section_index} must be an object")
            continue
        title = str(section.get("title", "")).strip()
        if is_unresolved(title):
            errors.append(f"section {section_index} has an unresolved title")
        if len(title) == 1 and title.isalpha():
            errors.append(f"section {section_index} has a malformed one-letter title: {title!r}")
        if title.lower() in seen_section_titles:
            errors.append(f"duplicate section title: {title!r}")
        seen_section_titles.add(title.lower())

        rows = section.get("rows")
        if not isinstance(rows, list) or not rows:
            errors.append(f"section {title or section_index!r} must contain rows")
            continue

        for row_index, row in enumerate(rows, start=1):
            row_count += 1
            label = f"section {section_index} row {row_index}"
            if not isinstance(row, dict):
                errors.append(f"{label} must be an object")
                continue

            if "visible_on_poster" not in row:
                row["visible_on_poster"] = True
            elif not isinstance(row["visible_on_poster"], bool):
                errors.append(f"{label} visible_on_poster must be a boolean")

            if row.get("visible_on_poster") is True:
                poster_row_count += 1
            elif row.get("visible_on_poster") is False:
                hidden_row_count += 1

            for field in ("start", "activity", "duration"):
                if field not in row or is_unresolved(row.get(field)):
                    errors.append(f"{label} missing or unresolved field: {field}")

            owner_required = row.get("owner_required", True)
            if not isinstance(owner_required, bool):
                errors.append(f"{label} owner_required must be a boolean")
                owner_required = True
            if owner_required and is_unresolved(row.get("role_taker")):
                errors.append(f"{label} missing or unresolved role_taker")

            try:
                row_start = parse_clock(str(row.get("start", "")))
            except ValueError as exc:
                errors.append(f"{label}: {exc}")
                row_start = None

            duration = row.get("duration")
            if isinstance(duration, bool) or not isinstance(duration, int) or duration <= 0:
                errors.append(f"{label} duration must be a positive integer number of minutes")
                duration = None

            if cursor and row_start and row_start != cursor:
                errors.append(
                    f"{label} starts at {row.get('start')} but should start at {cursor.strftime('%H:%M')}"
                )
            if cursor and duration:
                cursor += timedelta(minutes=duration)

            role_key = str(row.get("role_key", "")).strip()
            owner = str(row.get("role_taker", "")).strip()
            if role_key and owner and not is_unresolved(owner):
                prior_owner = role_owners.get(role_key)
                if prior_owner and prior_owner != owner:
                    errors.append(
                        f"role_key {role_key!r} has conflicting owners: {prior_owner!r} and {owner!r}"
                    )
                role_owners[role_key] = owner

            kind = str(row.get("kind", "")).strip()
            if kind == "internal_handoff":
                if row.get("visible_on_poster") is not False:
                    errors.append(f"{label} internal_handoff must set visible_on_poster to false")
                if row.get("owner_required") is not False:
                    errors.append(f"{label} internal_handoff must set owner_required to false")
            if kind in {"prepared_speech", "prepared_speech_evaluation"}:
                speech_index = row.get("speech_index")
                if not isinstance(speech_index, int) or speech_index <= 0:
                    errors.append(f"{label} requires a positive integer speech_index")
                elif kind == "prepared_speech":
                    speech_indexes.append(speech_index)
                    if row.get("requires_evaluation", True):
                        required_speech_indexes.append(speech_index)
                else:
                    evaluation_indexes.append(speech_index)

    speech_counts = Counter(speech_indexes)
    evaluation_counts = Counter(evaluation_indexes)
    for speech_index, count in speech_counts.items():
        if count != 1:
            errors.append(f"prepared speech index {speech_index} appears {count} times")
    for speech_index, count in evaluation_counts.items():
        if count != 1:
            errors.append(f"prepared speech evaluation index {speech_index} appears {count} times")
    for speech_index in sorted(set(required_speech_indexes)):
        if evaluation_counts[speech_index] != 1:
            errors.append(f"prepared speech {speech_index} requires exactly one matching evaluation")
    for speech_index in sorted(set(evaluation_indexes) - set(speech_indexes)):
        errors.append(f"evaluation {speech_index} has no matching prepared speech")

    computed = result.setdefault("computed", {})
    computed["row_count"] = row_count
    computed["poster_row_count"] = poster_row_count
    computed["hidden_row_count"] = hidden_row_count
    if poster_row_count == 0:
        errors.append("agenda must contain at least one poster-visible row")

    if start and cursor and cursor != start:
        computed_minutes = round((cursor - start).total_seconds() / 60)
        computed["total_minutes"] = computed_minutes
        computed["final_end"] = cursor.strftime("%H:%M")
    if declared_end and cursor and cursor != declared_end:
        delta = round((cursor - declared_end).total_seconds() / 60)
        direction = "overruns" if delta > 0 else "underruns"
        errors.append(
            f"timeline {direction} declared end {declared_end.strftime('%H:%M')} by {abs(delta)} minutes; "
            f"computed end is {cursor.strftime('%H:%M')}"
        )

    expected_minutes = result.get("expected_minutes")
    if expected_minutes is not None:
        if isinstance(expected_minutes, bool) or not isinstance(expected_minutes, int) or expected_minutes <= 0:
            errors.append("expected_minutes must be a positive integer")
        elif start and declared_end:
            window_minutes = round((declared_end - start).total_seconds() / 60)
            if window_minutes != expected_minutes:
                errors.append(
                    f"declared window is {window_minutes} minutes but expected_minutes is {expected_minutes}"
                )

    if "timer_rules" in result:
        errors.extend(validate_timer_rules(result.get("timer_rules")))

    intro_zh_present = not is_unresolved(result.get("toastmasters_intro_zh"))
    intro_en_present = not is_unresolved(result.get("toastmasters_intro_en"))
    if intro_zh_present and intro_en_present:
        errors.append("use only one of toastmasters_intro_zh or toastmasters_intro_en")
    intro_present = intro_zh_present or intro_en_present
    website_present = not is_unresolved(result.get("global_website"))
    if intro_present != website_present:
        errors.append("a Toastmasters introduction and global_website must be supplied together")
    if website_present:
        website = str(result["global_website"]).strip().rstrip("/")
        if website != "https://www.toastmasters.org":
            errors.append("global_website must use https://www.toastmasters.org")

    if result.get("show_officers") and not result.get("officers"):
        errors.append("show_officers is true but officers is empty")

    assets = result.setdefault("assets", {})
    contact = result.get("contact")
    qr_value = contact.get("qr_image") if isinstance(contact, dict) else ""
    qr_data, qr_error = resolve_local_image(qr_value, source_dir, "QR image")
    assets["qr_data_uri"] = qr_data
    if qr_error:
        errors.append(qr_error)

    logo_data, logo_error = resolve_local_image(result.get("logo_image", str(DEFAULT_LOGO)), source_dir, "logo image")
    assets["logo_data_uri"] = logo_data
    if logo_error:
        errors.append(logo_error)

    return result, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    parser.add_argument("output_html", type=Path, nargs="?")
    parser.add_argument("--profile", type=Path, default=None)
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()

    input_path = args.input_json.expanduser().resolve()
    if not input_path.is_file():
        parser.error(f"input JSON does not exist: {input_path}")

    meeting_data = load_json(input_path)
    profile_path = args.profile.expanduser().resolve() if args.profile else SKILL_ROOT / "data" / "club-profile.json"
    if profile_path.is_file():
        meeting_data = deep_merge(load_json(profile_path), meeting_data)

    normalized, errors = validate_and_normalize(meeting_data, input_path.parent)
    if errors:
        print(json.dumps({"ok": False, "errors": errors}, ensure_ascii=False, indent=2), file=sys.stderr)
        raise SystemExit(2)

    if args.validate_only:
        print(json.dumps({"ok": True, "computed": normalized.get("computed", {})}, ensure_ascii=False, indent=2))
        return

    if args.output_html is None:
        parser.error("output_html is required unless --validate-only is used")

    template_path = args.template.expanduser().resolve()
    template = template_path.read_text(encoding="utf-8")
    marker = "__AGENDA_DATA__"
    if template.count(marker) != 1:
        raise SystemExit(f"template must contain exactly one {marker} marker: {template_path}")

    render_payload = build_render_payload(normalized)
    payload = json.dumps(render_payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = template.replace(marker, payload)
    output_path = args.output_html.expanduser().resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")

    print(
        json.dumps(
            {
                "ok": True,
                "output": str(output_path),
                "computed": normalized.get("computed", {}),
                "profile": str(profile_path) if profile_path.is_file() else None,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
