---
article_id: 861aa8d1fb3fdc2b001f
source_content_hash: d612e5a244c32e71d53a80cb420b29fb6942b62f66c450dc755c17fa4e840545
generated_at: '2026-11-16T12:43:53+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d612e5a244c32e71d53a
source_anchor: approve templates and modify template settings in the Admin console,
  but not the authority to change other
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:52+00:00'
  source_content_hash: d612e5a244c32e71d53a80cb420b29fb6942b62f66c450dc755c17fa4e840545
  reading_scope: full_text
---

# Docs、Sheets、Slides、Forms 自定义模板管理新增管理员权限

博客介绍 G Suite 为自定义模板管理新增独立的 Docs Templates 权限。此前管理模板需授予完整的 Drive and Docs 权限；新权限仅允许批准模板和在 Admin console 中修改模板设置，不能更改其他 Drive、Docs、Sheets、Slides、Forms 设置。保留完整 Drive and Docs 权限的管理员仍可管理模板。

**阅读价值：**帮助管理员以更小权限粒度分配模板审核职责，实现规模化模板管理而不放开敏感管理设置。

**证据与限制：**该权限当时仅面向 G Suite Business、Education、Enterprise 版本；内容发布于2017年2月，权限体系现状以官方最新文档为准。

[原文](https://workspaceupdates.googleblog.com/2017/02/a-new-admin-privilege-for-managing.html)
