---
article_id: 34ebd0f001ea2daa6bc0
source_content_hash: d0983fd621cf86f41bc2c6e594a220bf84a0d9b239fb14f5f729071e14573a10
generated_at: '2026-11-16T12:57:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d0983fd621cf86f41bc2
source_anchor: This setting provides added security against session hijacking and
  user impersonation.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:41+00:00'
  source_content_hash: d0983fd621cf86f41bc2c6e594a220bf84a0d9b239fb14f5f729071e14573a10
  reading_scope: full_text
---

# 联系人 API 支持强制使用 SSL

博客介绍 Google Apps 管理员可在控制面板中强制联系人 API 使用 SSL，以增加防范会话劫持和用户冒充的安全性。设置影响 Contacts API、Domain Shared Contacts API 和 Google Apps Profiles API；该选项默认关闭，官方当时计划根据旧版应用的请求情况逐步为域启用。

**阅读价值：**适合管理员提高联系人相关 API 连接的传输安全，并评估旧版联系人应用的兼容性后启用。

**证据与限制：**该设置当时默认关闭，因为部分常用旧版联系人应用不支持 SSL；后续自动启用计划属于博客当时的安排，原文未说明实际执行结果。

[原文](https://workspaceupdates.googleblog.com/2012/12/enforce-ssl-on-contacts-apis.html)
