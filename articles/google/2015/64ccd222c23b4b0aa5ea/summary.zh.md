---
article_id: 64ccd222c23b4b0aa5ea
source_content_hash: 9873a8382e19293565fbd01f419f38d5104a4f307783f717ec8b0bbf322f0e92
generated_at: '2026-11-16T13:13:20+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9873a8382e19293565fb
source_anchor: These new APIs let you programmatically manage domains for your Google
  Apps account
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:20+00:00'
  source_content_hash: 9873a8382e19293565fbd01f419f38d5104a4f307783f717ec8b0bbf322f0e92
  reading_scope: full_text
---

# Admin SDK 新增域名管理 API

博客介绍 Admin SDK 新增域名管理 API，使企业开发者和管理员能够以编程方式管理 Google Apps 账户中的域名。Customers API 可将当前主域名与选定的次域名互换；Domains API 可添加或删除域名，并为主域名或次域名添加别名，其中次域名别名只能通过 API 添加。文章还说明，主域名更换后迁移到次域名的用户会受到特定限制，可再通过 Users API 重命名用户。

**阅读价值：**适合需要自动化企业域名迁移、品牌更名、域名增删和别名管理的管理员与开发团队。

**证据与限制：**主域名更换会对迁移到次域名的用户施加限制，具体规则需参考帮助中心；原文只描述 API 能力和发布信息，未说明操作回滚、验证流程或更广泛的兼容条件。

[原文](https://workspaceupdates.googleblog.com/2015/10/new-domain-management-features-in-admin.html)
