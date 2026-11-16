---
article_id: 55d510c031e5d47dab90
source_content_hash: 7f16f52363b133384b956c762410f5fad68be82fab838892c702edfb78da1283
generated_at: '2026-11-16T11:09:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7f16f52363b133384b95
source_anchor: increased the cell limit in Google Sheets from up to 10 million cells
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:01+00:00'
  source_content_hash: 7f16f52363b133384b956c762410f5fad68be82fab838892c702edfb78da1283
  reading_scope: full_text
---

# Google Sheets 单元格上限翻倍至 2000 万

博客宣布 Google Sheets 的单元格上限从最高 1000 万个提升至最高 2000 万个，适用于新建、现有和导入的文件。用户新建表格、扩展现有工作簿或从 Microsoft Excel (.xlsx) 和 CSV 文件导入大数据集时均可使用新上限。博客还预告计划提高导入表格的文件字节大小上限。

**阅读价值：**需要处理大型数据集的用户可利用更高上限在 Sheets 中容纳更多数据，减少因单元格限制拆分文件的需要。

**证据与限制：**该功能无管理员或最终用户设置，自动生效；导入文件字节大小上限的提升仅处于计划阶段，尚未发布。

[原文](https://workspaceupdates.googleblog.com/2026/09/doubled-cell-limits-in-google-sheets-now-generally-available.html)
