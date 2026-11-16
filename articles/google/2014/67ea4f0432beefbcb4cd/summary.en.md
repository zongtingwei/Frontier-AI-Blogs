---
article_id: 67ea4f0432beefbcb4cd
source_content_hash: 3b6543ba3957ceff7e9736be73191d059d78cbc748fbeceb538cb86285fe0c89
source_summary_hash: 5d39578be18f7444da0030a32fa0552bd304b28481bdc7e6f591087e205ea922
generated_at: '2026-11-16T12:53:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: see details of specific user actions within Google Calendar
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:12+00:00'
  input_hash: 7090eb59938c6e17a68ef3fb19da5719bab48e079972e402671c0f6fb8deb32f
---

# Easy troubleshooting using Calendar audit

The blog introduces the Calendar audit feature in Admin Reports, letting Google Apps admins see details of specific user actions within Google Calendar, including deleting or creating primary calendars, changes to event description, time, name or guest list, and changes to notifications and reminders. Access is via Reports > Audit > Calendar in the Admin console, and the audit data is also available via the Reports API. The feature is not available for Google Apps for Government customers.

## Practical use

Admins can use it to investigate unexplained Calendar changes such as deleted events, removed booked rooms, or invitee changes, or automate audit analysis via the API.

## Evidence and limitations

Describes the audit feature as of 2014; it logs only user actions within Calendar, and is unavailable to Government editions.

[Source](https://workspaceupdates.googleblog.com/2014/12/easy-troubleshooting-using-calendar.html)
