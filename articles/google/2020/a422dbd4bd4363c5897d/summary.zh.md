---
article_id: a422dbd4bd4363c5897d
source_content_hash: 0db0957680f705e33e524b2c7d7ab9cbb3742b15ac19c51b17ee660787d3862f
generated_at: '2026-11-16T12:41:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0db0957680f705e33e52
source_anchor: analyze large BigQuery datasets using familiar spreadsheet tools and
  operations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:11+00:00'
  source_content_hash: 0db0957680f705e33e524b2c7d7ab9cbb3742b15ac19c51b17ee660787d3862f
  reading_scope: full_text
---

# Connected Sheets正式发布，取代Sheets数据连接器

博客宣布Connected Sheets正式面向G Suite Enterprise和G Suite Enterprise for Education客户普遍可用，取代功能更有限的Sheets data connector。Connected Sheets将Google Sheets连接到BigQuery，用户无需SQL即可用公式、图表、数据透视表等表格操作分析大型数据集，并支持不预先提取数据即可在Sheets中分析可视化、通过Sheet预览数据以及安排数据刷新。该功能默认开启，使用前提是组织已设置BigQuery且用户可访问相应表或视图。

**阅读价值：**帮助数据使用者了解如何用熟悉的表格工具分析BigQuery数据，让不熟悉SQL的领域专家也能直接处理数据，减少对分析师的依赖。

**证据与限制：**仅限G Suite Enterprise和G Suite Enterprise for Education套餐，G Suite Basic、Business、Education和Nonprofits当时不可用；需具备BigQuery数据访问权限；数据规模为官方表述（博客称可分析petabytes级数据）。

[原文](https://workspaceupdates.googleblog.com/2020/06/connected-sheets-google-sheets-bigquery.html)
