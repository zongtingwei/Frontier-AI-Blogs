---
article_id: a8f17e60f19edcdf2c96
source_content_hash: 0584864f11eb8671b90f157f2d7da02dfc642ec792ee26652cedf26f44d11e1a
source_summary_hash: 575846c86e226617cb6d619f8b63ae6eba36ed6d9c5bcb8d71549372e3a92460
generated_at: '2026-11-16T13:00:12+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Event timezones - You can now specify the time zone for a given event
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:00:12+00:00'
  input_hash: 751713dfab4ed8c13a11aef00b87ad04ac6092f66953e8ab2e30fa4408ab9f29
---

# Google Calendar Adds Event Time Zones and Attendee Importance

The blog described two sets of features. Domains with “enable pre-release features” enabled could specify a time zone for an event and set different start and end time zones; domains without it could indicate the importance of a meeting for each attendee. Events appeared according to the user’s current time zone and remained correctly placed after switching to a destination time zone.

## Practical use

Useful for scheduling meetings across time zones and choosing between pre-release event time-zone support and attendee-importance labeling based on domain settings.

## Evidence and limitations

Event time zones required the administrator to enable the pre-release option. The blog provides no information about later rollout or measured time-zone conversion accuracy.

[Source](https://workspaceupdates.googleblog.com/2010/12/easier-to-schedule-events-event.html)
