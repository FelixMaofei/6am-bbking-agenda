---
name: 6am-bbking-agenda
description: Create accurate, English-first, illustrated A4 agenda posters for 6AM BBKING Advanced Toastmasters Club from role relays, meeting briefs, or prior agenda images. Use for 6AM会单, BBKING agenda, morning English Toastmasters agendas, timeline reconstruction, role parsing, visual generation, and agenda QA.
---

# 6AM BBKING Agenda

## Purpose

Turn a current 6AM BBKING meeting brief, role relay, spreadsheet, or prior agenda into a confirmed operational timeline and one illustrated A4 agenda poster. Treat the agenda as a live run sheet: facts and timing must be correct before visual work begins.

This Skill is self-contained. Do not import people, schedules, rules, venues, slogans, or defaults from another club.

## Fast Path

1. Read the supplied meeting material and produce one compact closure card containing confirmed facts, intentional omissions, and only the remaining blockers.
2. Normalize the meeting into `meeting.json`. Read `references/input-schema.md` and `references/meeting-rules.md`, then validate the complete operational timeline.
3. Show one poster-visible content truth plus a short list of hidden handoffs and omitted modules. Wait for content approval before drawing.
4. Read `references/creative-visual-brief.md` and `references/visual-workflow.md`. Produce one image-generation pack with one visual prompt and one exact visible-content block.
5. If the host provides image generation, create exactly one illustrated agenda poster. Otherwise deliver the generation pack and use the included HTML builder as the deterministic fallback.
6. Compare every visible word, name, date, time, duration, and role with the approved content truth. Revise only named defects.
7. Treat the chosen image as final only after the user explicitly approves that exact version. Create an A4 PDF only when requested.

Keep questions batched. Do not turn an ordinary weekly agenda into a long design exploration.

## Input Gate

Before final generation, resolve or intentionally omit:

- meeting format, meeting label, ISO date, weekday, timezone, and declared start/end;
- topic, Word of the Day, and Meeting Manager when displayed;
- every timeline row's activity, duration, order, and confirmed role taker;
- each prepared speech's speaker, slot duration, evaluator, and known title/project details;
- owners and durations for Table Topics, evaluations, General Evaluation, sharing, voting, awards, workshops, and other special modules when present;
- any officer list, organization line, contact CTA, QR, meeting ID, or current club claim intended for display;
- every supplied supporting image that should influence the poster.

Unknown facts are blockers or explicit omissions. Never print `TBD`, `TODO`, `Pending`, `待定`, or `待确认`. Do not silently assign someone to a role or infer consent from an old agenda.

## 6AM Boundaries

- Use `6AM BBKING Advanced Toastmasters Club` as the club identity.
- Treat the meeting as online, morning-oriented, and English-first.
- Standard meetings may use `06:00-07:00`, but the current declared window is authoritative. Special formats may end later.
- Keep Meeting Manager, Toastmaster of the Meeting, Table Topics Master, SAA, President, evaluators, and functionaries distinct unless current facts explicitly assign one person to several roles.
- Preserve supplied spelling, capitalization, punctuation, and bilingual aliases. Never invent or translate a person's name.
- Treat prior agendas and screenshots as structural or style references only, never as current facts.

## Timeline Contract

- Derive and verify the weekday from the ISO date.
- Begin the first row at the declared start and close the final row at the declared end.
- Recalculate every downstream start after an insertion, deletion, reorder, or duration change.
- Use positive integer-minute rows. Never hide a gap, overlap, negative residual, or silent compression.
- A non-visible allowance may use `kind: "internal_handoff"`, `owner_required: false`, and `visible_on_poster: false`. It remains in timing truth and must not contain sensitive text.
- Use `role_key` to keep repeated functionary appearances internally consistent.
- Bind every prepared speech requiring evaluation to exactly one evaluation with the same `speech_index`.

Validate with:

```bash
python3 scripts/build_agenda.py /absolute/path/to/meeting.json --validate-only
python3 scripts/build_agenda.py /absolute/path/to/meeting.json /absolute/path/to/agenda.html
```

The HTML builder uses Python 3, has no network dependency, and produces one self-contained A4 page.

## Brand Assets and Privacy

This repository intentionally contains no official Toastmasters logo binary, real QR code, member roster, meeting link, meeting ID, or historical member example.

- Use `logo_image` only when the user supplies an authorized current Toastmasters asset. Otherwise keep the text-only club identity.
- Use `contact.qr_image` only when the user supplies the current real QR. Otherwise omit it cleanly.
- Never generate, redraw, approximate, recolor, stretch, or decorate a Toastmasters logo.
- Never generate a fake QR code.
- Do not expose meeting links, credentials, private contact details, payment data, or unnecessary personal information in a public artifact.

Relative logo and QR paths are resolved from the meeting JSON folder and embedded into the fallback HTML as data URIs.

## Visual Contract

- True A4 portrait: `210:297` (about `0.707`), not `3:4`, `2:3`, or a phone screenshot.
- Use an illustrated editorial poster with a clear reading order: club/theme, date/time, operational agenda, timing/support information.
- Use sunrise energy, online English conversation cues, microphones/headsets, and international connection without implying a physical venue.
- Keep equal participants visually equal. Without approved portraits, prefer one anonymous representative figure or a non-human metaphor.
- Use Loyal Blue `#004165`, True Maroon `#772432`, Cool Gray `#A9B2B1`, and Happy Yellow `#F2DF74` as anchors.
- Generate one visual direction at a time. Do not ask an image model to infer or rewrite meeting facts.

## QA and Output

Before delivery, confirm:

- date/weekday, every start time, duration, owner, section order, and declared end match the approved truth;
- prepared speeches and evaluations map correctly;
- no old people, old meeting facts, fake logo, fake QR, or cross-club residue appears;
- all text is readable with no clipping, overlap, pseudo-text, or missing footer content;
- the final image is actually A4-like; a `1024x1536` image is `2:3`, not exact A4;
- any PDF is exactly one A4 portrait page.

Keep the source set together in the current meeting folder: validated `meeting.json`, content truth, image-generation pack, supplied authorized assets, adopted PNG, and optional HTML/PDF. Report what was validated, what was visually checked, and any intentional omission.
