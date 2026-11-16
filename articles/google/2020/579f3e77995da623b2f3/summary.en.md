---
article_id: 579f3e77995da623b2f3
source_content_hash: e780d002860cb65158cee45fb8e37be2d3e274ae7557504f0879d3facae4e156
source_summary_hash: fab4fd3859225f9a3d0f12b01f9f6d1cdbbbb478c1db3aabf1d095219ea5eaa3
generated_at: '2026-11-16T12:41:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the calendar IDs associated with newly created secondary calendars
  and resources will have a new format
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:40+00:00'
  input_hash: 31e5b2af388396cadf02b561b6ca8c04fa52793859eb28f9b4f6c7b425a7f8e8
---

# Format change for secondary Calendar and resource calendar IDs

The blog announced that starting June 3, 2020, calendar IDs for newly created secondary calendars and resources would use a new format that no longer includes the G Suite account domain name. Resource calendar IDs changed from {domain}_{random characters}@resource.calendar.google.com to {random characters}@resource.calendar.google.com, and secondary calendars similarly dropped the domain before @group.calendar.google.com.

## Practical use

Alerts developers or admins who maintain scripts that parse or extract domain names from resource or secondary calendar IDs to update their scripts; the change is purely cosmetic and affects no Calendar functionality.

## Evidence and limitations

The change rolled out on Rapid and Scheduled Release domains as an extended rollout (potentially longer than 15 days) starting June 3, 2020, and applies only to newly created calendars; existing calendar IDs are unchanged.

[Source](https://workspaceupdates.googleblog.com/2020/05/change-to-format-of-secondary-calendar.html)
