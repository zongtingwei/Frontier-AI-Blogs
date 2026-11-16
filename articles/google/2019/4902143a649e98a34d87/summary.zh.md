---
article_id: 4902143a649e98a34d87
source_content_hash: 15e3fbb3218acdf22d20b115faf21500270d98fd175e3d1a3a8828910af5f453
generated_at: '2026-11-16T12:42:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 15e3fbb3218acdf22d20
source_anchor: import and analyze data from Zendesk in Google Sheets with a new data
  connector
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:12+00:00'
  source_content_hash: 15e3fbb3218acdf22d20b115faf21500270d98fd175e3d1a3a8828910af5f453
  reading_scope: full_text
---

# Zendesk 数据连接器作为 Google Sheets 附加组件上线

博客介绍 Data Connector for Zendesk 附加组件已在 G Suite Marketplace 上线，可在 Google Sheets 中导入并分析 Zendesk 数据。用户可搜索工单并将结果返回到表格、列出工单和指标、加载以前的搜索，以及刷新已有的查询结果；创建新搜索时可选导入字段并设置查询条件。

**阅读价值：**面向使用 Zendesk 做客服和客户运营的团队，可将工单数据载入 Google Sheets 做分析，并可保存查询配置复用。

**证据与限制：**附加组件通过 Zendesk API 提取数据，当时对数据的更改不会反映到 Zendesk（单向）；若组织仅允许安装白名单应用，管理员需先将该附加组件加入白名单。

[原文](https://workspaceupdates.googleblog.com/2019/11/zendesk-dataconnector-sheets.html)
