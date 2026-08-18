# Agenda JSON Input Schema

Use UTF-8 JSON. See `../examples/valid-standard-meeting.json` and `../examples/valid-speech-marathon.json` for anonymous working fixtures.

## Required Top-Level Fields

```json
{
  "club_name": "6AM BBKING Advanced Toastmasters Club",
  "meeting_label": "15th Meeting",
  "meeting_format": "Standard",
  "date": "2026-08-06",
  "weekday": "Thu.",
  "meeting_time": "06:00-07:00",
  "topic": "Current Topic",
  "word_of_day": "Current Word",
  "meeting_manager": "Confirmed Name",
  "sections": []
}
```

- `date` must use `YYYY-MM-DD`.
- `weekday` may use `Thu.`, `Thursday`, or another recognized English weekday; the builder derives and checks it.
- `meeting_time` must use 24-hour `HH:MM-HH:MM` with an ASCII hyphen.
- `meeting_format` is explicit per meeting, for example `Standard`, `Speech Marathon`, or `Workshop`.
- `expected_minutes` is optional. When present, it must equal the declared window.
- `time_display` is optional display copy. It does not replace the canonical `meeting_time` used for validation.
- `meeting_id`, `quote`, and other meeting-specific display fields are optional, but must come from the current brief.
- Use exactly one of `toastmasters_intro_zh` or `toastmasters_intro_en` together with `global_website` for an optional Toastmasters introduction card. Source current wording from an official page or the current meeting owner; do not preserve time-sensitive organization counts as a permanent default.

## Section and Row Fields

```json
{
  "title": "Prepared Speech Session",
  "rows": [
    {
      "start": "06:21",
      "activity": "Prepared Speech 1",
      "details": [
        "Title: Example Speech",
        "Path: MS | Project: L1 Ice Breaker"
      ],
      "duration": 7,
      "role_taker": "Member Name/昵称",
      "kind": "prepared_speech",
      "speech_index": 1
    }
  ]
}
```

- `start`, `activity`, positive integer `duration`, and `role_taker` are required for normal rows.
- `details` is an optional array for title, Pathways, project, bilingual explanation, or another second line.
- `owner_required` is an optional JSON boolean and defaults to `true`. Set it to `false` only for an explicit buffer or combined block where no single owner is printed.
- `role_key` links repeated appearances of one functionary. For example, Timer introduction and report should share `role_key: "timer"`; conflicting names will fail validation.
- Use `kind: "prepared_speech"` plus `speech_index` for a prepared speech.
- Use `kind: "prepared_speech_evaluation"` plus the same `speech_index` for its evaluation.
- Set `requires_evaluation: false` only when the current format explicitly has no matching evaluation.
- An unavailable speech title or Pathways project may be absent after the user chooses intentional omission. Do not insert `TBD`, `Pending`, or another placeholder into `details`.

The builder requires continuous row starts. Represent a transition or technical buffer as a real internal row instead of leaving an unexplained time gap.

### Hidden Internal Handoff

`visible_on_poster` is an optional JSON boolean and defaults to `true`. `false` removes a row only from the poster/HTML agenda table and from the Exact Visible Content block. The row remains part of the operational timeline and still participates in:

- required-field checks;
- start-time continuity and total duration;
- declared-end validation;
- role-key consistency and speech/evaluation mapping.

Use this exact pattern for two planned 30-second handoffs:

```json
{
  "start": "06:20",
  "activity": "Compact handoff allowance (2 x 30 sec)",
  "duration": 1,
  "kind": "internal_handoff",
  "owner_required": false,
  "visible_on_poster": false
}
```

Do not use the string `"false"`, `0`, or `null` for either boolean field; only the JSON booleans `true` and `false` are valid. A row with `kind: "internal_handoff"` must set both `visible_on_poster: false` and `owner_required: false`. Visibility is not a role-validation escape hatch.

Durations remain positive integer minutes. Combine two 30-second handoffs into one hidden minute instead of introducing `0.5`. If the count is odd, resolve the remaining 30 seconds before Gate 1.

This field is not a privacy or redaction mechanism. Hidden row text remains embedded in the self-contained HTML data payload even though it is absent from the rendered table. Never put sensitive notes in a row merely because it is hidden.

## Optional Club/Profile Modules

```json
{
  "logo_image": "assets/current-authorized-logo.png",
  "organization_line": "Area 05 | Division D | District 118",
  "contact": {
    "label": "Contact VPM to join us!",
    "qr_image": "assets/current-vpm-qr.png"
  },
  "show_officers": true,
  "officers": [
    {"role": "President", "name": "Confirmed Current Name"}
  ],
  "pathways": [
    {"code": "MS", "en": "Motivational Strategies", "zh": "激励策略"}
  ],
  "meeting_rules": ["Current confirmed rule"],
  "club_features": {
    "en": "Current confirmed English feature copy.",
    "zh": "当前确认的中文特色文案。"
  }
}
```

- Relative `logo_image` and `qr_image` paths are resolved from the meeting JSON folder.
- The builder embeds only user-supplied local logo and QR images into the output HTML as data URIs. Both are optional.
- This public Skill distributes no official logo binary. If no authorized logo is supplied, the HTML uses a text-only club identity.
- Do not use `show_officers: true` without a current roster.
- Omit uncertain modules instead of printing placeholders in a final agenda.

## Stable Support Fields

Mission and values may be included when their wording has been checked against a current official source:

```json
{
  "mission": "We empower individuals to become more effective communicators and leaders.",
  "values": "Respect, Integrity, Service and Excellence.",
  "global_website": "https://www.toastmasters.org"
}
```

The included Timer fixture uses three 6AM club bands with a separate Bell row: `+15 sec`, `+30 sec`, `+30 sec`. Confirm this club-specific rule before each live agenda. Keep the Red row as `Time is up`; do not merge the bell grace into the red signal.

If the current poster intentionally omits a stable support item for space, record that decision in the content truth's explicit omission list instead of silently dropping it.

## Optional Profile Overlay

The builder accepts:

```bash
python3 scripts/build_agenda.py meeting.json agenda.html --profile current-club-profile.json
```

It also auto-reads `data/club-profile.json` if that file exists. Per-meeting JSON overrides profile fields. Keep the profile dated and revalidate volatile fields before live delivery.

## Validation-Only Mode

```bash
python3 scripts/build_agenda.py meeting.json --validate-only
```

Exit codes:

- `0`: validation passed.
- `2`: content or timeline validation failed.

Do not bypass a nonzero result for a final agenda.

On success, `computed.row_count` counts the full operational timeline. `computed.poster_row_count` counts rendered agenda rows and `computed.hidden_row_count` counts rows marked `visible_on_poster: false`.

## Shared-HTML Privacy

The builder validates the complete operational timeline but injects only an allowlist of rendered fields into the self-contained HTML. Hidden handoff rows, `meeting_id`, arbitrary internal notes, source paths, and unused JSON fields are not embedded. Still search the final HTML source for private meeting links, IDs, contact details, or internal notes before external sharing.
