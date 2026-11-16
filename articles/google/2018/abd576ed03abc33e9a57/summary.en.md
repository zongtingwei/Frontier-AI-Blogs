---
article_id: abd576ed03abc33e9a57
source_content_hash: ff7edb0f728f5924bd0469cf7c8083127f9e155bec5f7a07901646a64fca43fd
source_summary_hash: 577bb70e5636b98323881a164f4f291fde931d4676e1c90f306a0f35eeab3f8e
generated_at: '2026-11-16T12:52:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: users who don’t use Calendar will now always be sent an email when
  an event is created
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:54+00:00'
  input_hash: 2365418e21175a23621898d4641e7f8dbcab2d1b79cb185d9c19406b27b76e95
---

# Non-Google Calendar Users Will Now Always Receive Update Notifications via Email

This post announces a change in how Google Calendar communicates event updates to attendees who don't use Google Calendar: these users will now always receive an email when an event is created, updated, or deleted, because some calendar systems previously would not update details without an email, leaving information outdated. The "don't send" notification choice when creating or changing events applies only to Google Calendar attendees, whose events stay up to date regardless; the Calendar API also adds a sendUpdates parameter to support this.

## Practical use

Helps organizations understand how event updates reach attendees on other calendar systems; developers can consult the sendUpdates parameter documentation.

## Evidence and limitations

Describes behavior as of 2018 and applies to all G Suite editions; Scheduled Release lagged Rapid Release by two weeks.

[Source](https://workspaceupdates.googleblog.com/2018/10/non-google-calendar-users-receive-email-updates.html)
