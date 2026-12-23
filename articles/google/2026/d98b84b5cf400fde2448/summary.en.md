---
article_id: d98b84b5cf400fde2448
source_content_hash: 3b438b46030434ab930d96713e2870f0ab5229fc45550337b26a1133c86150e8
source_summary_hash: 13e40d6f4fa5b96d8f6c23fdb141650849a55dbc9873400be2ea96f50944f699
generated_at: '2026-12-23T04:37:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you can configure default event durations and meeting buffers per calendar
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:38:29+00:00'
  input_hash: fa73e65496c5d28c8018dbb24bb545d51019a17d04c5d338296171d0cf96e407
---

# Schedule meetings with a default 5-minute buffer in Google Calendar

Google Calendar is expanding its account-level Speedy meetings setting into per-calendar "Event duration & buffer" settings. New meetings can automatically start 5 minutes late (a 30-minute 9:00 slot becomes 9:05–9:30), end 5 minutes early (9:00–9:25), or have no buffer; admins can set organization-wide defaults in the Admin console by domain or organizational unit, users can override defaults for each calendar they own or manage, and users with Speedy meetings enabled are migrated to the "end 5 minutes early" option. Users configure this under Settings > Settings for my calendars > [calendar name] > Event duration & buffer.

## Practical use

Admins can set a uniform default buffer for their organization, while assistants, delegates, and users managing multiple calendars can customize meeting durations per calendar to avoid back-to-back scheduling without breaks.

## Evidence and limitations

At launch the feature was available to all Google Workspace customers, Workspace Individual subscribers, and personal Google accounts; per-calendar configuration requires "Make changes and manage sharing" permission on that calendar. It is only configurable in Google Calendar on the web, and rollout was gradual on both the user and admin sides.

[Source](https://workspaceupdates.googleblog.com/2026/11/schedule-meetings-with-default-buffer-google-calendar.html)
