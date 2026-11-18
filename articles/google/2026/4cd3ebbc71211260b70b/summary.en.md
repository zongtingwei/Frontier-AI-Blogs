---
article_id: 4cd3ebbc71211260b70b
source_content_hash: 598f12cc73946b9228dfb6179362f1204247c19d20683ed04cca113b32509478
source_summary_hash: a0ce96db59fcfdcc772eff9f34355353e50e8a5b0f51eb025706c86ef0acc9e2
generated_at: '2026-11-18T03:09:55+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: This feature leverages Gemini models to apply data classification labels
  to files in Google Drive
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:55+00:00'
  input_hash: 523fa7d359453a87775aea7b51e5125e5a168a9bd5ac89d2663994bf19291ee5
---

# Gemini-Powered Data Classification Becomes Generally Available in Google Drive

The blog says Gemini AI classification in Google Drive became generally available after open beta. Administrators can use natural-language instructions instead of manually labeling training files, test instructions to preview labels, and view near-real-time metrics for labeled-file counts, user acceptance and Drive inventory. Labels support DLP, retention and audit workflows at scale; administrators control labels, instructions and scope, authorized editors or owners can accept or modify labels, and audit logs retain these events.

## Practical use

Administrators can use the documented console path to deploy and pretest classification instructions, monitor coverage and acceptance through reports, connect labels to DLP, retention and audit processes, and identify where human review and model limits apply.

## Evidence and limitations

At the time, each organization could have one active Gemini instruction model and up to five AI classification models overall. High-quality verdicts typically required at least 50 words and 200 characters of readable or OCR-extracted text; client-side-encrypted files and non-text media without readable text were skipped, and manual or DLP labels were not overwritten. Backfill could take weeks or months, updated instructions did not rescan old files, availability was license-specific, and processing followed US or Europe data-region settings.

[Source](https://workspaceupdates.googleblog.com/2026/11/gemini-powered-data-classification-in-Google-Drive-is-now-generally-available.html)
