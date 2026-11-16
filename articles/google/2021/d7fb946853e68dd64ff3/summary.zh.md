---
article_id: d7fb946853e68dd64ff3
source_content_hash: a2b4a6c848b901010e29844b33d0d48c3772f3489634a99e048d9a3e613da4f2
generated_at: '2026-11-16T11:52:16+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a2b4a6c848b901010e29
source_anchor: Cloud Search now supports Optical Character Recognition (OCR) based
  text extraction for PDFs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:15+00:00'
  source_content_hash: a2b4a6c848b901010e29844b33d0d48c3772f3489634a99e048d9a3e613da4f2
  reading_scope: full_text
---

# Cloud Search 为含图片的 PDF 新增 OCR 文本提取支持

博客介绍 Cloud Search 新增基于 OCR 的文本提取功能，支持对含图片的 PDF（如扫描的合同、工程标注文档、客户发票）建立索引并使其可搜索。功能默认开启，但 PDF 必须以 Asynchronous Indexing 模式提交且仅含图片。

**阅读价值：**帮助管理员了解直接索引扫描 PDF 而无需先离线提取文本的方法，提高用户查找扫描文档的效率。

**证据与限制：**仅面向 Google Workspace Enterprise Plus 和 Google Cloud Search 客户，不适用于多数 Business、Education 及 G Suite Basic/Business 版本；须使用异步索引模式且 PDF 仅含图片。

[原文](https://workspaceupdates.googleblog.com/2021/05/optical-character-recognition-support-for-pdfs-cloud-search.html)
