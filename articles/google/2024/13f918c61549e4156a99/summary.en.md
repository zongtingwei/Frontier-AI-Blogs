---
article_id: 13f918c61549e4156a99
source_content_hash: b2222ef7d42b5cca97408d5c347b6384683d378f9b9971e44c3953cbbee99410
source_summary_hash: f3738070e6173036a33dd3028aadae347200d6a795bd75411d3255ecdc1e6361
generated_at: '2026-11-16T11:40:07+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: New and existing events from Gmail that are scheduled for a future
  date
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:07+00:00'
  input_hash: f8697553a70520a6c7d3a9c0fbdf4c7adf2d2bd960f9114a9150743cbad8335e
---

# Calendar API distinguishes events created from Gmail

Starting May 30, 2024, future-dated events created from Gmail use the eventType “fromGmail” in the Calendar API, show the email recipient as organizer, and support filtering in Events.list and Events.watch. Calendar clients may render them differently and link back to the original email.

## Practical use

Developers can identify email-imported events, revise filtering logic, and avoid restricted updates to fromGmail events. Currently, only reminders, colorId, visibility, status, and extendedProperties may be updated.

## Evidence and limitations

The post says rollout is gradual by domain; filtering for eventType “default” will no longer return events extracted from emails. No end-user action is required.

[Source](https://workspaceupdates.googleblog.com/2024/05/google-calendar-api-event-type-fromgmail.html)
