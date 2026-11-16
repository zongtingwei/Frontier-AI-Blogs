---
article_id: a3d1ff9a8ffd103c8fd8
source_content_hash: 28ce52231f353c0605f298ff792f1312e2811db50c6d9cdc5ed407aba4dac874
generated_at: '2026-11-16T11:47:23+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 28ce52231f353c0605f2
source_anchor: Using the Cloud Search Query API, admins can specify a filter condition
  that will be pre-applied
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:22+00:00'
  source_content_hash: 28ce52231f353c0605f298ff792f1312e2811db50c6d9cdc5ed407aba4dac874
  reading_scope: full_text
---

# Cloud Search Query API 支持 Suggest Filters

Cloud Search 引入 Suggest Filters，管理员可通过 Cloud Search Query API 为关键词建议预先指定过滤条件。用户输入查询时，建议会依据这些条件生成，例如按国家筛选与条件匹配的文档，从而减少无关建议。

**阅读价值：**适合为特定搜索应用配置领域过滤条件，改善建议相关性并减少搜索时间。

**证据与限制：**功能面向 Cloud Search 客户，且需要管理员或开发者通过 API 配置；博客未提供相关性提升或节省时间的量化结果。

[原文](https://workspaceupdates.googleblog.com/2022/07/suggest-filters-cloud-search-query-api.html)
