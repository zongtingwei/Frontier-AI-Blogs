---
article_id: e5e1ca1dd60ce99cc429
source_content_hash: 3fff1a71db31ede7b75a503e35990b11ec8028bb31b891ab8e40d0df2a7b2355
source_summary_hash: d7fa71ed6cb5e9e879e407c3020f5f0b2a699b2caba48e8e586f0f8e622047ff
generated_at: '2026-11-16T12:44:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: allow users to book resources that are shared as ‘See only free/busy’
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:01+00:00'
  input_hash: 37eab4187e3320ec99cbcae6efb467ccd426302b23bc132940a0b742bdfa64c3
---

# Google Calendar adds booking for resources shared as ‘See only free/busy’

The blog explains that when internal sharing for secondary calendars is set to 'Hide event details,' new calendar resources were shared as 'See only free/busy' domain-wide, which prevented users from booking them and required admins to share resources as 'See all event details.' A new Admin console setting now allows users to book resources shared as 'See only free/busy,' letting admins hide sensitive event details by default without blocking bookings and avoiding per-resource sharing edits.

## Practical use

Helps admins keep event details private while allowing normal booking of rooms and other resources, removing manual per-resource configuration.

## Evidence and limitations

The setting defaults to off for existing Apps customers, so existing resource booking settings do not change; admins only; reflects the announcement at that time.

[Source](https://workspaceupdates.googleblog.com/2016/01/book-resources-that-are-shared-as-see.html)
