---
article_id: 3dfed182dc1515a161f8
source_content_hash: 98b55949b9c329cd753458edf37b41e9631ed0b9acc6cb915ae6d81a29e71f4c
generated_at: '2026-11-16T11:46:11+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 98b55949b9c329cd7534
source_anchor: To further improve security for our customers, we are changing the
  default session length to 16 hours
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:11+00:00'
  source_content_hash: 98b55949b9c329cd753458edf37b41e9631ed0b9acc6cb915ae6d81a29e71f4c
  reading_scope: full_text
---

# 缩短 Google Cloud 默认会话时长以提升安全性

博客介绍将现有 Google Cloud 客户的默认会话时长设为16小时；原先设置为“永不过期”的会话也会改为16小时。会话到期后，用户需重新登录；管理员可按组织设置1至24小时的时长、重新认证方式，并将特定应用加入受信任列表。该控制适用于 Google Cloud 控制台、gcloud 命令行工具及需要 Google Cloud scopes 的其他应用。

**阅读价值：**可用于限制凭据或设备被盗后的持续访问时间，支持云安全和合规管理；管理员可按组织调整会话策略，并处理第三方 SAML IdP 和服务器到服务器应用的兼容性。

**证据与限制：**这是博客中的当时更新，针对 Google Cloud 服务连接，不适用于 Gmail 等 Google 服务连接。第三方 IdP 可能在 IdP 会话仍有效时透明地重新认证；部分应用不适合重新认证流程，需单独评估或加入受信任列表。

[原文](https://workspaceupdates.googleblog.com/2023/03/google-cloud-session-length-default-update.html)
