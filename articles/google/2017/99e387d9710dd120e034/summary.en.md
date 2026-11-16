---
article_id: 99e387d9710dd120e034
source_content_hash: 7c544267e8eac4020bd3fb2100ee2da05cc9eed6ba35851fd5e0b47b4b081e39
source_summary_hash: 512f0ca53fdf70be4fc1748aacbb263cf55a7b41b847735118a808c1777c0fcd
generated_at: '2026-11-16T12:53:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: always show the latest available metrics for each data source
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:36+00:00'
  input_hash: 86044e4a090c222aedb8c8ed96b986ce9c402c4e5c1dde50cdd5f9b7c9b9a215
---

# Admin Reports Now Show the Latest Available Data

The Admin console changed Highlights, Aggregate Reports, and Security reports to show the latest available metric for each data source by default and removed the date picker; delayed metrics are identified with “latest data available” text, and some stale values may carry an asterisk. The Reporting API was unaffected, and administrators could still query historical date ranges through the API; the report controls for the last 7 days, last month, and last 6 months continued to work.

## Practical use

The change helped administrators distinguish currently available data from delayed metrics and reduced confusion between a report date and data freshness while preserving historical queries through the Reporting API.

## Evidence and limitations

“Latest” meant the latest data available from each source and could still be delayed; the post noted that Docs reporting data could be delayed by three or more business days. The change affected the Admin console display only, not the Reporting API.

[Source](https://workspaceupdates.googleblog.com/2017/04/updates-to-admin-console-to-always-show-latest-date-date-picker-removal.html)
