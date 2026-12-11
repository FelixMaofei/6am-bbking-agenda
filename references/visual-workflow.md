# 6AM BBKING Image-Generation Workflow

## Goal

Turn one validated 6AM meeting into one illustrated A4 agenda poster with the host's available image-generation tool. When no image tool is available, still deliver the exact prompt, exact content block, validated JSON, and self-contained HTML fallback.

## Before Drawing

Complete Gate 0 and Gate 1 from `production-fast-path.md`:

- date and weekday agree;
- every operational row has a start, duration, activity, and confirmed owner when required;
- the timeline closes at the declared end;
- speeches and evaluations map correctly;
- every optional module and supplied asset is explicitly included or omitted;
- unresolved placeholders are absent.

Run:

```bash
python3 scripts/build_agenda.py meeting.json --validate-only
```

Rows with `visible_on_poster: false` remain in timing truth but must not enter the poster or exact visible-content block.

## Image-Generation Pack

### Block A — Visual Prompt

Adapt `creative-visual-brief.md` to the current topic, format, density, approved references, people direction, and supplied assets.

### Block B — Exact Visible Content

Use this reading order:

```text
[HEADER]
Club:
Meeting:
Format:
Theme:
Date:
Time + timezone:
Word of the Day:
Meeting Manager:
Organization line: INCLUDE / OMIT
Contact CTA: INCLUDE / OMIT

[AGENDA]
01 | HH:MM | Activity | N min | Role Taker
02 | HH:MM | Activity | N min | Role Taker
...

[SPEECH DETAILS]
Speech 1 title:
Speaker:
Path / Level / Project:
Evaluator:
...

[TIMER RULES]
...

[OPTIONAL MODULES]
Officers: INCLUDE / OMIT
Pathways: INCLUDE / OMIT
Meeting Rules: INCLUDE / OMIT
Club Features: INCLUDE / OMIT

[AUTHORIZED ASSETS]
Official Toastmasters asset: supplied / omit
Current real QR: supplied / omit
```

Copy exact spelling and punctuation from the approved truth. List each poster-visible row exactly once. Record clean omissions; never print placeholders.

## Generate One Poster

- Send Block A and Block B together to the available image tool.
- Ask for one true-A4 portrait result, not variants or a contact sheet.
- Use an illustrated hero plus a visual timeline or modular cards, not an Excel-like grid.
- If content is dense, use tighter grouping; never drop a confirmed row.
- Run a prompt-conflict check so people count, representation, format, and asset instructions do not contradict one another.

## Reference and Asset Boundaries

- User-supplied images may guide style only unless they are confirmed current content.
- The validated content block is the only meeting-fact source.
- Never copy an old agenda's people, issue number, venue, theme, organization line, logo, or QR.
- Never ask a model to invent a Toastmasters logo or QR.
- Use the bundled globe or the organizer’s authorized replacement. Composite the original logo after illustration and use only a current supplied QR.
- A QR is accepted only when the final exported image scans.

## Visual QA

- [ ] True A4-like portrait, one flat poster, no mockup or browser chrome.
- [ ] Illustrated and memorable, not a beautified spreadsheet.
- [ ] Club, meeting label, format, theme, date, weekday, time, timezone, Word of the Day, and manager are exact.
- [ ] Every visible agenda row appears once, in order, with exact start, duration, activity, and role taker.
- [ ] Every speech title, speaker, Path/Level/Project, and evaluator is exact.
- [ ] No pseudo-text, typo, invented fact, stale roster, or other-club content appears.
- [ ] Authorized logo is exact when present; current QR scans when present.
- [ ] Text remains readable at phone preview size and full-page zoom.
- [ ] Equal participants receive equal visual weight.
- [ ] Actual PNG dimensions and ratio are recorded; print delivery has a checked one-page A4 PDF preview.

## Directed Revision

Edit the selected image with:

```text
CHANGE ONLY
- <exact defect and replacement>

KEEP UNCHANGED
- composition, illustration, palette and every already-correct field
```

A factual change requires JSON revalidation. A visual-only change keeps Block B frozen. Stop after the user approves the selected result.
