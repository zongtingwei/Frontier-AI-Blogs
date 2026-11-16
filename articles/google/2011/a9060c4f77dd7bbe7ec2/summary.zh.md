---
article_id: a9060c4f77dd7bbe7ec2
source_content_hash: ae97534e9928339e1bb529da6714eab03363f6fa2e80ece3b252ff4d2dcbb81f
generated_at: '2026-11-16T12:58:55+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ae97534e9928339e1bb5
source_anchor: The API now supports HTML-encoded strings in the Email Signature field
  as well
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:58:54+00:00'
  source_content_hash: ae97534e9928339e1bb529da6714eab03363f6fa2e80ece3b252ff4d2dcbb81f
  reading_scope: full_text
---

# Email Settings API 支持 HTML 签名

博客介绍 Google Apps Email Settings API 的 Email Signature 字段新增 HTML 编码字符串支持。该 API 可为应用域中的用户设置默认签名，因此管理员或开发者可以通过接口配置包含 HTML 内容的默认邮件签名。

**阅读价值：**适用于批量配置域用户默认签名，并在签名需要 HTML 编码内容时使用 API 自动化设置。

**证据与限制：**原文只说明字段支持 HTML 编码字符串，没有列出允许的 HTML 标签、渲染差异、长度限制或安全行为。

[原文](https://workspaceupdates.googleblog.com/2011/07/html-signatures-support-in-email.html)
