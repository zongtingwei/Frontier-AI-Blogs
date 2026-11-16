---
article_id: a3d1ff9a8ffd103c8fd8
source_content_hash: 28ce52231f353c0605f298ff792f1312e2811db50c6d9cdc5ed407aba4dac874
source_summary_hash: 84b2fc3d323b08e45263b6a0ad27989319933acd2b18e3cd52db0d79d600f84c
generated_at: '2026-11-16T11:47:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Using the Cloud Search Query API, admins can specify a filter condition
  that will be pre-applied
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:25+00:00'
  input_hash: b33267a889817ecf93dd89ad9a87fd8424f24fc2e884f7e5d8c9b925af33f803
---

# Suggest Filters for the Cloud Search Query API

Cloud Search introduced Suggest Filters, allowing administrators to specify filter conditions through the Cloud Search Query API. The conditions are pre-applied to keyword suggestions as users type, such as filtering by a country so that suggestions reflect matching documents and contain fewer irrelevant results.

## Practical use

Useful for configuring domain-specific filters in a search application, improving suggestion relevance and potentially reducing search time.

## Evidence and limitations

The feature targeted Cloud Search customers and required configuration through the API by administrators or developers. The blog provided no quantitative measurement of relevance or time savings.

[Source](https://workspaceupdates.googleblog.com/2022/07/suggest-filters-cloud-search-query-api.html)
