---
article_id: a1f88158e9cd208516a9
source_content_hash: fc90b76107cc7a7015c717f521ba5ace3dfa4acfc174a478f00bae9d5f28285d
generated_at: '2026-11-16T12:42:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: fc90b76107cc7a7015c7
source_anchor: collaborators and other stakeholders can view up to 10,000 rows of
  data from BigQuery
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:54+00:00'
  source_content_hash: fc90b76107cc7a7015c717f521ba5ace3dfa4acfc174a478f00bae9d5f28285d
  reading_scope: full_text
---

# 用 BigQuery 数据连接器在 Google Sheets 中分析大数据集

博客介绍 Sheets 新增 BigQuery 数据连接器，最终用户可通过 Data > Data Connectors > BigQuery 在电子表格界面查看最多 10,000 行 BigQuery 数据，并配合 Explore、图表和数据透视表分析，避免额外导出 CSV。仅具备 Sheets 编辑权限和 BigQuery 表查看权限的用户可刷新数据集。该功能适用于 G Suite Business、Enterprise、Education 等版本，不含 Basic 和 Nonprofits。

**阅读价值：**帮助非数据分析师在熟悉的表格界面查看和分析 BigQuery 数据，指导管理员和用户了解权限要求、共享可见性规则，以及后续可用 Apps Script 和宏录制安排自动刷新。

**证据与限制：**单张表格最多显示 10,000 行数据；功能当时处于分阶段扩展推出（可能超过 15 天），不适用于 G Suite Basic 和 Nonprofits 版本。

[原文](https://workspaceupdates.googleblog.com/2019/01/bigquery-google-sheets-analyze-data.html)
