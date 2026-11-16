---
article_id: 8148df7a961712398922
source_content_hash: d266013e370b683237bf02af14f859ecb1985dbcff44ad7e09d4ccfd452d6da9
generated_at: '2026-11-16T11:34:01+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d266013e370b683237bf
source_anchor: OIDC is a modern authentication layer built on top of the OAuth 2.0
  protocol
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:00+00:00'
  source_content_hash: d266013e370b683237bf02af14f859ecb1985dbcff44ad7e09d4ccfd452d6da9
  reading_scope: full_text
---

# 自定义 OpenID Connect 单点登录配置正式开放

博客宣布自定义 OpenID Connect（OIDC）配置的单点登录正式开放，管理员可通过第三方身份提供商配置登录，由 Google 充当服务提供商。此前除 SAML 外仅支持预配置的 Microsoft Entra ID OIDC 配置；此次扩展了身份接入选择，功能默认关闭，管理员可将登录配置分配给用户群组或组织部门。

**阅读价值：**为组织评估第三方身份提供商与 Google 服务的单点登录集成提供配置方向，并明确按群组或组织部门分配的方式。

**证据与限制：**当时适用于除 Essentials Starter 和 Workspace Individual 外的 Workspace 客户，也支持 Cloud Identity 与 Cloud Identity Premium；没有终端用户设置，文中未提供具体提供商兼容性测试或安全对比结果。

[原文](https://workspaceupdates.googleblog.com/2025/11/single-sign-on-with-custom-openid.html)
