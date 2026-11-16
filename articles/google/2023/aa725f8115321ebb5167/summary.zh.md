---
article_id: aa725f8115321ebb5167
source_content_hash: ee96153b13c06edbcf9551610b8980559d851f7d20e2c73912f485dcc4134a02
generated_at: '2026-11-16T11:43:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ee96153b13c06edbcf95
source_anchor: you can now import and convert sensitive Excel files into Google Sheets
  with client-side encryption
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:27+00:00'
  source_content_hash: ee96153b13c06edbcf9551610b8980559d851f7d20e2c73912f485dcc4134a02
  reading_scope: full_text
---

# 加密Excel文件可导入为客户端加密Google Sheets

博客介绍开放测试功能：用户可将敏感的加密Excel文件导入并转换为启用客户端加密的Google Sheets，原加密Excel文件不会因编辑加密表格而改变。当前仅支持加密.xlsx文件，导入时会忽略Sheets不支持的Excel功能，文件上限为20MB、500万单元格。

**阅读价值：**组织可在客户端加密范围内处理表格数据，同时保留原始Excel文件，适合受控的数据迁移和协作编辑。

**证据与限制：**功能处于开放测试，仅适用于Enterprise Plus、Education Standard和Education Plus；不支持其他Excel或表格类型，且有文件大小、单元格数量及功能兼容限制。

[原文](https://workspaceupdates.googleblog.com/2023/08/import-convert-excel-files-into-client-side-encrypted-google-sheets.html)
