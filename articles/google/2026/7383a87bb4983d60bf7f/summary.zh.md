---
article_id: 7383a87bb4983d60bf7f
source_content_hash: 616f18bed3d276f28724c1c62ddb85a9026bbf8267b1cb25b2dd3c2f627a4ebc
generated_at: '2026-11-16T08:42:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 616f18bed3d276f28724
source_anchor: Google Sheets now supports compact form layout for pivot tables, which
  keeps multi-level pivot tables readable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:42:37+00:00'
  source_content_hash: 616f18bed3d276f28724c1c62ddb85a9026bbf8267b1cb25b2dd3c2f627a4ebc
  reading_scope: full_text
---

# Google Sheets 数据透视表新增紧凑式布局

博客介绍 Google Sheets 为数据透视表新增紧凑式（compact form）布局：所有行字段嵌套在同一列中，通过缩进和内联展开/折叠按钮展示层级，可减少多层透视表的水平滚动。此前导入含紧凑式透视表的 Excel 文件会被转换为大纲式布局，现在导入时保留原布局，导出回 Excel 时也维持该结构。功能于2026年10月22日起向 Rapid Release 域 gradual rollout，11月6日起向 Scheduled Release 域推出，面向所有 Workspace 客户和个人账户。

**阅读价值：**帮助用户在 Sheets 中选择合适的透视表布局，减少多层级表格的横向滚动；处理含紧凑式透视表的 Excel 文件时可保持结构一致，避免导入导出后布局被改变。

**证据与限制：**内容来自2026年10月的官方产品更新公告，反映当时的发布计划；无管理员控制选项，功能可见性最长需15天逐步推出。

[原文](https://workspaceupdates.googleblog.com/2026/10/apply-compact-form-layout-for-pivot-tables-in-Google-Sheets.html)
