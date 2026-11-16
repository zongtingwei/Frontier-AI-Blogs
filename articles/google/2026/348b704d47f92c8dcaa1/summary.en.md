---
article_id: 348b704d47f92c8dcaa1
source_content_hash: 59ca6e0b43645b949a4cb4ef1e321f9c4cb901586c1bd1a43f3d7b880ced11f8
source_summary_hash: 5c5566ba7ea208048f68053db2ca27901be8e803deb9ea21db6d06ac6fe2ba85
generated_at: '2026-11-16T11:09:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: map separate data series to their own unique x-axis, rather than forcing
  all series in a single chart
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:55+00:00'
  input_hash: 421691c42cfb52837f6efb24d81481d89f6a449ba3e8ee20c99f9a854869fff8
---

# Create and Import Scatter Charts with Multiple x-Series in Google Sheets

The blog announces that Google Sheets now supports creating and editing scatter charts with multiple independent x-series, letting users map separate data series to their own unique x-axes instead of forcing all series to share one horizontal domain. The feature also improves import/export compatibility with Microsoft Excel: previously, importing Excel files with multiple x-series scatter charts dropped the extra axes and reverted to a single x-axis; such configurations are now preserved when moving spreadsheets between platforms.

## Practical use

Users plotting series with different x-axis values can do so directly in Sheets, and multi-x-axis chart settings survive round-trips between Sheets and Excel, avoiding manual rebuilding.

## Evidence and limitations

There is no admin control; gradual rollout started July 29, 2026 (Rapid) and August 14, 2026 (Scheduled) with up to 15 days for visibility; available to all Google Workspace customers and personal Google account users.

[Source](https://workspaceupdates.googleblog.com/2026/07/create-and-import-scatter-charts-with-multiple-x-series-in-Google-Sheets.html)
