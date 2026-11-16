---
article_id: 716723dc3d0994709f4c
source_content_hash: 28a20c46eb0463b954a1158dd987e436618c11c687f053a7a6f0a23592b720d0
source_summary_hash: 10ca312caa222471d81abf0d21678a362cb21485e74d24dc86d5993a81b321dd
generated_at: '2026-11-16T11:08:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini queries run against the full dataset in BigQuery, not just what’s
  visible
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:26+00:00'
  input_hash: 94b3fa24dcb828d03f7fc84a18898c99596a39eb52baad4a6d1f2b5e2a63ccd1
---

# Analyze BigQuery Data Using Natural Language with Gemini in Google Sheets

The blog introduces a way to analyze BigQuery data in Google Sheets: after connecting via Connected Sheets, users can conversationally query and analyze the data with Gemini. Queries run against the full BigQuery dataset, not just what is visible in the spreadsheet, supporting natural-language questions, follow-up comparisons, and describing a dashboard need that Gemini turns into a new tab with formulas, pivot tables, and charts. Rollout begins October 19, 2026, and is ON by default for admins.

## Practical use

Business users can complete end-to-end analysis from querying to dashboard review without leaving Sheets; data teams can shorten their backlog of one-off report and data-pull requests.

## Evidence and limitations

Applies only to spreadsheets connected to BigQuery with users having query permission; availability is limited to specific Workspace editions and Google AI subscriptions per the blog, with gradual rollout of up to 15 days for visibility.

[Source](https://workspaceupdates.googleblog.com/2026/10/analyze-bigquery-data-using-natural-language-with-Gemini-in-Google-Sheets.html)
