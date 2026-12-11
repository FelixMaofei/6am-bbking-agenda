# 6AM BBKING Weekly Production Fast Path

## Target

When the source package is complete, produce one checked first poster in about 8-12 minutes of active work, excluding image-generation queue time and waiting for user confirmation. This is a working target, not a reason to skip validation.

Keep weekly production separate from reusable Skill improvement.

## Gate 0 — One-Pass Intake

Ask no chain of small questions. Produce one closure card with four groups:

1. **Confirmed:** current meeting facts supplied or verified.
2. **Proposed defaults:** only planning values that still require current approval.
3. **Intentionally omitted:** unavailable or unwanted fields that can disappear cleanly.
4. **Still blocking:** facts whose absence changes timing, ownership, visible meaning, supplied brand assets, or people representation.

Cover format, date/weekday, declared start/end, timezone, topic, Word of the Day, Meeting Manager, all activity owners/durations, speech-evaluation mapping, optional modules, current logo/QR use, and people direction in that single card.

A historical agenda can suggest modules, but never proves current facts.

## Gate 1 — Content and Timeline

1. Build `meeting.json` as the complete operational timeline.
2. Represent planned transitions explicitly. For every two 30-second handoffs, use one hidden one-minute row:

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

3. Run:

```bash
python3 scripts/build_agenda.py meeting.json --validate-only
```

4. Show one content truth containing every poster-visible field, the final end time, speech/evaluation mapping, and explicit omissions. Mention hidden handoff minutes once; do not print hidden rows as agenda items.
5. After user approval, freeze `meeting.json` and the content truth. Any factual change returns to Gate 1.

## Visual Contract

Before drawing, freeze:

- brand palette and the meeting-specific visual metaphor;
- page hierarchy and exact visible modules;
- people direction and fairness rule;
- authorized logo and real QR inclusion or clean omission;
- true-A4 intent and the fallback for a non-A4 model output.

Use the bundled 头马识途 globe unless the organizer selects another authorized image or a text-only header.

## One Image, Then Directed Revision

1. Create one image-generation pack: one visual prompt plus one exact visible-content block.
2. If an image tool exists, generate exactly one poster. Otherwise deliver the pack and verified HTML fallback.
3. Compare every visible field with the frozen truth and inspect hierarchy, fairness, contrast, and actual page ratio.
4. Route feedback correctly:
   - fact/timing change: update JSON and revalidate;
   - text-rendering defect: edit only named text defects;
   - visual preference: change only the visual-contract delta;
   - distorted logo/QR: remove it and use the supplied original locally, or omit it.

Do not restart visual exploration for a local correction.

## Ratio and Delivery

Image models often return `1024x1536` (`2:3`), which is not true A4 (`210:297`). Measure the actual file.

- For screen sharing, state the actual ratio.
- For print, run `scripts/make_a4_print_pdf.py`, inspect the padded preview, and confirm no clipping or unreadably small text.
- Keep a selected draft separate from the final adopted image. Name a version final only after the user selects that exact file.

Stop once the requested current-meeting result is correct and approved.
