---
article_id: 34462e3db130956f4ffa
source_content_hash: 4010061d0cd81472d8caf2c97c0050010a7f7e93fa076094a8c6b334d9c5dab8
source_summary_hash: eacccb33b9454a193b8a56b462261a35ecb15000715ed322569c158c56e62f2b
generated_at: '2026-11-16T12:51:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we’re removing some Drive metrics from the Admin console Reports API
  starting May 29th, 2018
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:51:52+00:00'
  input_hash: 81af0f9e8c56516079b8385b06001e774e832d35e6253ff61d0a0869ce294d93
---

# Reminder: Absolute Metrics Removed from the Admin Console Reports API

The blog reminds readers that starting May 29, 2018, absolute count metrics for Google Drive would be removed from the Admin console Reports API and replaced by activity-based metrics. The change had been announced earlier, and the Admin console interface had been updated in October 2017. The old metrics would no longer be available through the Reports API after that date.

## Practical use

Scripts and data pipelines using the Drive reporting API needed to move to activity-based metrics and review reports or alerts that depended on absolute counts.

## Evidence and limitations

The source gives the removal date and metric category but no specific field names, replacement mapping, or migration code; it is a 2018 change reminder.

[Source](https://workspaceupdates.googleblog.com/2018/05/reminder-absolute-metrics-removed-from.html)
