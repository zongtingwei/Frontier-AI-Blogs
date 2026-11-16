---
article_id: 4282ad388bc207542bed
source_content_hash: 36dbed1969f16305649e976bd4ad96197306046163349c95e97da82e63211110
generated_at: '2026-11-16T11:51:46+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 36dbed1969f16305649e
source_anchor: We're introducing document previews for Cloud Search, allowing users
  to preview search results
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:46+00:00'
  source_content_hash: 36dbed1969f16305649e976bd4ad96197306046163349c95e97da82e63211110
  reading_scope: full_text
---

# Cloud Search 新增文档预览

Google Cloud Search 新增文档预览，用户可在搜索结果页查看文件快照后再打开链接。该功能支持 Google Docs、Sheets、Slides、PDF、Microsoft Word 等常见格式，有助于区分标题相似的文档；用户只能预览自己有权限访问的文件。

**阅读价值：**搜索者可先确认文档内容是否相关，减少打开错误结果的次数；管理员可在搜索应用或数据源级别启用预览。

**证据与限制：**该功能默认关闭，启用需要满足开发者文档中的前置条件和限制。博客仅说明可预览大多数常见格式，没有列出完整格式覆盖或预览质量指标。

[原文](https://workspaceupdates.googleblog.com/2022/02/document-previews-in-google-cloud-search.html)
