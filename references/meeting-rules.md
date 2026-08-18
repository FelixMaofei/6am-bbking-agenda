# 6AM BBKING Meeting Rules

## Authority Order

Use sources in this order:

1. the current user's explicit corrections and approval;
2. the current meeting notice or current club profile;
3. the current role relay, speech projects, and evaluator confirmations;
4. historical agendas and screenshots as structural examples only.

Never let an older agenda supply a current date, person, role, organization line, QR, meeting ID, officer roster, or club claim.

## Meeting Formats

### Standard

Possible modules include:

1. Meeting Rules Introduction (SAA)
2. Opening Remarks (President)
3. Toastmaster of the Meeting Introduction
4. Functionary Introductions
5. Table Topics
6. Prepared Speeches (`0-N`)
7. Table Topics Evaluation
8. Prepared Speech Evaluations (`0-N`)
9. General Evaluation
10. Functionary Reports
11. Moment of Truth or another confirmed sharing segment
12. Voting Moment, Best Brain King, or Wishing Well when present
13. Closing Remarks

This is a module library, not a mandatory fixed sequence. Preserve the current order and remove absent modules cleanly.

### Speech Marathon

- Support many prepared speeches and matching evaluations.
- Use the declared meeting window; do not force the event to end at 07:00.
- Bind each speech index to its evaluation index.
- General Evaluation may be present even when Table Topics is absent.

### Workshop / Special / Contest

- Require an explicit title, owner, duration, internal sequence, and position in the meeting.
- Do not invent Table Topics, prepared speeches, voting, or awards when the current format omits them.

## Planning Defaults

Use these only when the user asks for a proposed plan and the current brief does not provide durations:

- SAA rules: 1 minute
- President opening: 2 minutes
- Toastmaster introduction: 1 minute
- Timer or Grammarian introduction: 1 minute each
- Prepared speech: use the confirmed project timing; 7 minutes is only an example slot
- Table Topics Evaluation: 5 minutes
- Prepared Speech Evaluation: 3 minutes each
- Timer report: 2 minutes
- Grammarian report: 3 minutes
- Moment of Truth or Sharing: 6 minutes
- Closing: 3 minutes

Treat these as planning suggestions, not historical facts. Ask for approval before the content gate.

Do not omit transition time from the operational mathematics. Combine every two planned 30-second handoffs into one hidden one-minute row:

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

Resolve an unmatched 30 seconds before approval. Never introduce a negative residual, overlap, or unexplained gap.

## Date and Window Validation

- Require an ISO date such as `2026-09-03`.
- Derive the English weekday from the date.
- Never infer a date from a meeting number.
- Standard meetings may use `06:00-07:00` in `Asia/Shanghai`, but the current declared window wins.
- The first row must begin at the declared start and the final row must end at the declared end.

## Role Separation and Consent

- Meeting Manager is not automatically Toastmaster of the Meeting.
- Toastmaster of the Meeting is not automatically Table Topics Master.
- SAA is not automatically Meeting Manager or Toastmaster.
- Table Topics Evaluation, General Evaluation, and Prepared Speech Evaluation are distinct roles.
- Timer or Grammarian introductions and reports normally share one owner through `role_key`; any change must be explicit.
- Moment of Truth or Sharing needs its own confirmed facilitator.
- A person is confirmed only when the current relay assigns that role or the current user confirms consent. Do not silently assign兼任.

## Speech Modeling

For each prepared speech, keep these concepts separate:

- speech index;
- speaker;
- title;
- Pathways path, level, and project when known;
- agenda slot duration;
- official project timing signals when supplied;
- evaluator;
- project-specific participants such as an interviewer.

An unavailable title or Pathways project may be intentionally omitted after the user confirms the slot, speaker, duration, and evaluator. Never print a placeholder in the final agenda.

## Display Names

- Preserve exact spelling, capitalization, punctuation, and supplied bilingual aliases such as `English Name/昵称`.
- Keep display identity separate from signup commentary.
- Do not infer gender, age, ethnicity, pronunciation, English spelling, or Chinese nickname from a name.

## Optional Official Content

The following common wording may be used only after checking a current official source or current club-approved source:

- Toastmasters International mission;
- Toastmasters International values;
- global website `https://www.toastmasters.org`;
- Pathways names and current program terminology.

Do not freeze time-sensitive country, club, or member counts inside the Skill.

## 6AM Timer Fixture

The anonymous example ships with these club-specific display and bell bands:

- short speech (`<= 3 min`): green with 1 minute left, yellow with 30 seconds left, red at time, bell after 15 seconds;
- medium speech (`> 3 min` and `<= 10 min`): green with 2 minutes left, yellow with 1 minute left, red at time, bell after 30 seconds;
- long speech (`> 10 min`): green with 5 minutes left, yellow with 2 minutes left, red at time, bell after 30 seconds.

These are not universal Toastmasters rules. Confirm them against the current 6AM meeting brief before printing. Keep project eligibility timing separate from the club's bell or forced-stop grace.

## Mutable Modules

Require current confirmation before displaying:

- meeting label and meeting number style;
- Area, Division, District, or club ID;
- officer roster;
- contact CTA and QR;
- meeting link or meeting ID;
- club features and meeting rules;
- any claim using `only`, `唯一`, `first`, or another superlative.

Use the spelling `Wishing Well` unless the current meeting intentionally uses another name.
