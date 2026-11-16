---
article_id: 6553a9f4e8870637afbf
source_content_hash: db66af86023182c9bdfc85b49d3efb3b577b74662625a2c7889f72977a1e63f5
generated_at: '2026-11-16T11:09:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: db66af86023182c9bdfc
source_anchor: drag and drop rows and columns on a pivot table to match specific
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:08+00:00'
  source_content_hash: db66af86023182c9bdfc85b49d3efb3b577b74662625a2c7889f72977a1e63f5
  reading_scope: full_text
---

# Google Sheets 数据透视表支持手动排序与拖拽重排

博客介绍 Google Sheets 数据透视表新增自定义排序功能，用户可拖拽行列标题手动重排，支持多项同时移动、父子层级联动，且自定义排序状态可在刷新、筛选和跨会话时保留。同时改进与 Microsoft Excel 的互操作性：导入含自定义排序的 Excel 工作簿时保留原排序，导出回 Excel 也保留排序，实现往返兼容。

**阅读价值：**帮助依赖特定业务层级或汇报顺序的报表制作者摆脱升降序限制；处理含手动排序透视表的 Excel 文件时无需再担心排序丢失。

**证据与限制：**无管理员控制项；Rapid Release 域自2026年9月22日、Scheduled Release 域自10月5日起逐步推送（最长15天）；适用于所有 Google Workspace 客户及个人账号用户。

[原文](https://workspaceupdates.googleblog.com/2026/09/manually-reorder-and-custom-sort-pivot.html)
