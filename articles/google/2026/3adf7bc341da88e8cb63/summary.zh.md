---
article_id: 3adf7bc341da88e8cb63
source_content_hash: 2ea6a083f5c9612d02fc59881214c7891186131149039cedea89148acfe51fff
generated_at: '2026-11-16T11:09:50+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2ea6a083f5c9612d02fc
source_anchor: Sheets now fully supports importing Excel pivot tables that are backed
  by table ranges
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:50+00:00'
  source_content_hash: 2ea6a083f5c9612d02fc59881214c7891186131149039cedea89148acfe51fff
  reading_scope: full_text
---

# Google Sheets 改进 Excel 文件导入：表格与关联数据透视表

博客介绍 Google Sheets 在从 Microsoft Excel 导入文件时的两项改进：Excel 表格现在可直接导入为 Sheets 表格；同时完整支持导入基于表格范围的 Excel 数据透视表。此前 Excel 表格不会转为 Sheets 表格，关联表格的数据透视表会被替换为静态网格；新改进使导入后数据结构和格式保持完好，无需手动重建即可直接使用。

**阅读价值：**从 Excel 迁移到 Sheets 的用户可保留表格结构和格式，避免透视表变为静态数据后需手工重建，节省转换工作量。

**证据与限制：**表格导入已在 Rapid 与 Scheduled Release 域开放；关联数据透视表导入自 2026 年 8 月 11 日起渐进式推出（最长 15 天可见）；两项功能无管理员控制；面向所有 Google Workspace 客户及个人账户用户。

[原文](https://workspaceupdates.googleblog.com/2026/08/improved-file-import-google-sheets-tables.html)
