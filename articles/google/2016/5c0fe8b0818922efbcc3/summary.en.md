---
article_id: 5c0fe8b0818922efbcc3
source_content_hash: c955ec96e54e760e078006aa9a6d716011eb040e6a96d99839e081541433af78
source_summary_hash: d8c1f8b32ac75a0a50f46bfb26341d05c74aeda26e95057c5097c5796e81ef6d
generated_at: '2026-11-16T12:44:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adding new Hangouts metrics to the [Reports API]
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:53+00:00'
  input_hash: d19c45af53e95c7c411f25556dc4b5c74890c8626f244115ff44ca993246066f
---

# New Hangouts Metrics and Changes to Google+ Activity Metrics

This blog announced that Google added new Hangouts metrics to the Reports API (part of the Admin SDK), tracking video calls by platform (Android, iOS, web, cfm), including call counts, total call minutes, and video conference counts such as gplus.num_video_calls_android. Additionally, because a number of Google+ components and integrations (e.g., Hangouts, YouTube Comments, Photos) had been unbundled from the core Google+ product, Google+ activity metrics (1/7/30-day active users) were changed to reflect only Google+ users, so admins may notice changed numbers.

## Practical use

Helps admins and developers understand the names and purposes of the new Hangouts video call metrics and why Google+ active user numbers changed, avoiding misreading of report data.

## Evidence and limitations

A 2016 official update announcement describing metric definitions at that time; the drop in Google+ activity metrics stems from product unbundling rather than decreased usage.

[Source](https://workspaceupdates.googleblog.com/2016/08/new-metrics-on-hangouts-and-changes-to.html)
