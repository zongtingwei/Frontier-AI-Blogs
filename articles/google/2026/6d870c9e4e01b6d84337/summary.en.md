---
article_id: 6d870c9e4e01b6d84337
source_content_hash: 35b2f66c4836b18fdf3352d13c75d4510809240163eb9d7ccf3763582ec09d9c
source_summary_hash: e0e5308ef65505a05bd93213193f47db997ebd49106ea3bd622f799d5dc92bf5
generated_at: '2026-11-16T11:33:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: DLP rules scan free-text fields in the event, including the event’s
  title, description, and location fields.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:49+00:00'
  input_hash: b918bb5fc270f7d6a7473f56b4431143e5b0a189f63de189dd6d5bd8adaaac46
---

# Google Calendar DLP beta expands to event titles, locations, and descriptions

The blog introduced a Google Calendar DLP beta that extended sensitive-data protection from meeting invitation attachments to free-text fields such as event titles, descriptions, and locations, with options to audit, warn, or block policy-violating creation and updates. Rules followed the owner's organizational unit, using the event organizer for primary calendars and the calendar owner for secondary calendars; web users received pop-up notifications, while blocked updates on Android, iOS, or through the API triggered automated explanatory emails.

## Practical use

Useful for bringing calendar text into organizational data loss prevention policies and explaining blocked actions to users.

## Evidence and limitations

At the time, participation required applying before February 27, 2026, and waiting for email notification. The feature was off by default and could be enabled by organizational unit or group. The announcement listed only specified Enterprise, Frontline, Education, and Cloud Identity Premium editions, with some edition names run together in the source; it provided no detection accuracy or leakage reduction data.

[Source](https://workspaceupdates.googleblog.com/2026/02/data-loss-prevention-policies-for.html)
