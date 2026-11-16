---
article_id: 45bdfba7dd7c40f59bc1
source_content_hash: 4ef6aecd264fc9af7b19c81f9571ad97666ba195352719147270d519882f0cd2
source_summary_hash: 2d3f0c95df0c77a75e81e5efea523b1d0224747c650eebac63e56a7c8668d7f2
generated_at: '2026-11-16T12:43:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’re rolling out the support for event details in availability lookups
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:13+00:00'
  input_hash: 68e82b3c0f6c0dcfd9a7c81b4e507df01ce0ed6da5e54275ce65679262d7925b
---

# Event details now supported by Calendar Interop

The blog announced that Google Calendar Interop with Microsoft Exchange added support for event details in availability lookups: admins can opt in to sharing event title, location, and guest response status when users use Calendar's Find a Time or Outlook's Scheduling Assistant. The blog also noted a recently improved authentication mechanism, and that using the feature likely requires regenerating Exchange credentials with the credential generation tool and updating the availability address space.

## Practical use

Admins can learn the configuration steps for enabling event details sharing, including credential regeneration and availability address space updates, improving cross-system scheduling in coexistence environments.

## Evidence and limitations

It is an admin opt-in feature likely requiring regenerated Exchange credentials; available to all G Suite editions with full rollout of 1–3 days, impacting admins and all end users.

[Source](https://workspaceupdates.googleblog.com/2018/04/event-details-now-supported-by-calendar.html)
