---
article_id: 34462e3db130956f4ffa
source_content_hash: 4010061d0cd81472d8caf2c97c0050010a7f7e93fa076094a8c6b334d9c5dab8
source_summary_hash: 1ef11d847d8ceec650540a96eeaca692fc7ed3410d03915c94e9c91a742951b7
generated_at: '2026-12-17T05:36:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: we’re removing absolute count metrics, which have been replaced by
  activity based metrics
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:34+00:00'
  input_hash: 1eb11a711b87ff0bc5729b5fae67bf8ca94320f15acf76f46525264f8a1683b1
---

# Reminder: Drive Absolute Count Metrics Removed from the Admin Console Reports API

The blog reminded readers that, starting May 29, 2018, some Google Drive absolute count metrics would be removed from the Admin console Reports API because they had been replaced by activity-based metrics. The old metrics would no longer be available through that API. Google said the change had been announced a year earlier and that the Admin console interface had been updated the previous October.

## Practical use

It provides a historical migration deadline and reminds administrators and developers of that period to replace dependencies on old absolute count metrics with activity-based metrics.

## Evidence and limitations

This is only a product-change reminder. It does not enumerate affected metrics, replacement fields, or code-migration steps, and it does not establish the API's current status.

[Source](https://workspaceupdates.googleblog.com/2018/05/reminder-absolute-metrics-removed-from.html)
