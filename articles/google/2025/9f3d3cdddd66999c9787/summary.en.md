---
article_id: 9f3d3cdddd66999c9787
source_content_hash: 3a953000a9a466f977a99c5eb6a9c225ab88282a9282571572aaa253c4a2c92c
source_summary_hash: 49ab8c85ca35afecdb0a7e4884fd7cf6d8bd8e27f68bbb94b78877f2f17541a0
generated_at: '2026-11-16T11:37:14+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Admins can export Gemini Audit logs to BigQuery Export for further
  analysis of user activity
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:14+00:00'
  input_hash: 3a6d91111bc1cb1069823a8a2e978dbb403c31e01a19e42a3431d2c125126ed8
---

# Gemini audit logs can be exported to BigQuery

The blog announced that administrators could export Gemini audit logs to BigQuery to further analyze user interactions with Gemini across Workspace apps. This supplemented previously announced access through the Reporting API, security investigation tool, and audit investigation tool, and was already available to eligible Rapid Release and Scheduled Release domains at publication, with no end-user action required.

## Practical use

It provided a data entry point for incorporating Gemini activity logs into BigQuery workflows to investigate and analyze organizational usage.

## Evidence and limitations

Eligible editions were limited to Frontline Standard and Plus, Enterprise Standard and Plus, Education Standard and Plus, and Enterprise Essentials Plus. The post did not specify log fields, retention periods, export latency, or analytical results, so it did not establish the precise scope of audit coverage.

[Source](https://workspaceupdates.googleblog.com/2025/08/export-gemini-audit-logs-to-bigquery.html)
