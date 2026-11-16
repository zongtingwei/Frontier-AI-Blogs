---
article_id: 144e7f62896c2d99ee6d
source_content_hash: d9957012ba0517f55ba4680e1930b82c0be6084db197b611a61533bdbd16c929
generated_at: '2026-11-16T11:42:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d9957012ba0517f55ba4
source_anchor: You can now import and convert sensitive Excel files into Google Sheets
  with client-side encryption
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:35+00:00'
  source_content_hash: d9957012ba0517f55ba4680e1930b82c0be6084db197b611a61533bdbd16c929
  reading_scope: full_text
---

# 加密 Excel 文件可导入并转换为客户端加密 Sheets

博客宣布该功能正式可用：启用客户端加密后，用户可以把敏感 Excel 文件导入并转换为 Google Sheets，同时保留客户端加密带来的密钥控制。仅支持 .xlsx 文件；导入时不支持的 Excel 功能会被忽略，文件上限为 100MB，最多导入 1000 万个单元格。管理员可在域、组织单位或群组级别启用客户端加密。

**阅读价值：**适合需要在 Google Sheets 中协作处理敏感 Excel 数据、又要求组织控制加密密钥和身份认证服务的团队。

**证据与限制：**仅面向 Enterprise Plus、Education Plus 和 Education Standard；不支持其他 Excel 或表格文件类型，且导入存在 100MB 和 1000 万单元格限制。不支持的 Excel 特性会被忽略，实际可用性取决于管理员是否启用客户端加密。

[原文](https://workspaceupdates.googleblog.com/2024/02/import-convert-excel-files-into-client-side-encrypted-google-sheets-now-generally-available.html)
