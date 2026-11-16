---
article_id: 854aeb4af5f0eabe5dcf
source_content_hash: cc5d72c9116e92e1e4af3b5800f7a2b791def9fbeb154568be5f19252ddae272
generated_at: '2026-11-16T11:52:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: cc5d72c9116e92e1e4af
source_anchor: delegate their credentials to collaborators to allow them to refresh
  or edit analysis as needed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:38+00:00'
  source_content_hash: cc5d72c9116e92e1e4af3b5800f7a2b791def9fbeb154568be5f19252ddae272
  reading_scope: full_text
---

# Connected Sheets 支持委托访问让协作者分析 BigQuery 数据

博客介绍部分 Google Workspace 版本的管理员可允许用户在 Connected Sheets 中委托 BigQuery 访问权限。管理员启用该设置后，拥有 BigQuery 数据访问权的用户可将凭据委托给协作者，使其按需刷新或编辑分析。该功能默认关闭；新连接时用户会看到要求明确选择 ON 或 OFF 的对话框，也可选择对所有后续连接保持（sticky）该设置。2022年7月12日起逐步推出。

**阅读价值：**帮助管理员决定是否在企业内启用委托访问，以及了解哪些 Workspace 版本支持该功能；用户可据此在熟悉的表格操作（公式、图表、数据透视表）中分析大型 BigQuery 数据集而无需 SQL。

**证据与限制：**仅面向 Enterprise Essentials、Enterprise Standard、Enterprise Plus、Education Standard、Education Plus 等版本，不适用于 Essentials、Business Starter/Standard/Plus、Education Fundamentals、Frontline、Nonprofits 及 G Suite Basic 和 Business 客户。

[原文](https://workspaceupdates.googleblog.com/2022/07/analyze-connected-sheets-data-with-delegated-access.html)
