---
article_id: 678db5a134222170f5cf
source_content_hash: 53f9c68183b70a462558289bc17ce26d47a3ba2e6791b9f448127d0404ff6af8
source_summary_hash: 34fbef896b0cd21b0f110f25581c4d63284af3ee7cb7ed611463774e678b1434
generated_at: '2026-11-16T11:34:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: developers can connect dropdowns to external data sources that query
  and filter results in real-time
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:09+00:00'
  input_hash: 6cb17a37dfdbcf057ca97d47fe5716cc260136816dd98435649a9a9498daddb7
---

# Google Chat app dropdowns support dynamic external data sources

The blog introduced dynamic external data sources for Google Chat app dropdowns, allowing queries and filtering as users typed for workflows with thousands of options, such as ticket assignment or file selection from large databases. The update supported fuzzy search and search-as-you-type for static and remote sources across the web, Android, and iOS; developers could also set a minimum character count to trigger queries, while Google stated that dynamic loading avoided latency associated with large static lists.

## Practical use

Guides developers designing selection controls with many candidates, using input thresholds to control query triggering and reducing manual navigation through long lists.

## Evidence and limitations

The announcement stated that the feature was available at the time to all Workspace customers and Workspace Individual subscribers. Developer implementation was required, with no administrator or end-user setting. Performance improvements were official descriptions without latency measurements or load-test results.

[Source](https://workspaceupdates.googleblog.com/2026/03/new-dynamic-data-source-support-for-dropdowns-in-Google-Chat-apps.html)
