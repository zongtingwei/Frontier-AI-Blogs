---
article_id: 1dd9c1f1995eadfcce76
source_content_hash: bb9b27be818ed9d037c7c5e9a7682d81828be1635733d59a06d732f75941ba68
generated_at: '2026-11-16T12:45:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bb9b27be818ed9d037c7
source_anchor: When selected, all third-party apps are denied access to Workspace
  and end user data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:56+00:00'
  source_content_hash: bb9b27be818ed9d037c7c5e9a7682d81828be1635733d59a06d732f75941ba68
  reading_scope: full_text
---

# 新增设置可阻止第三方 API 访问 Workspace 数据

博客介绍一个可阻止所有第三方 API 访问 Google Workspace 和终端用户数据的新设置。启用后，所有 OAuth 2.0 作用域都会被拒绝，用户也不能用 Workspace 账号登录第三方应用或网站；未授权应用会显示授权错误。

**阅读价值：**管理员可在 Security > API controls 中统一阻断不符合安全政策的第三方应用，减少其请求登录、邮件等敏感信息的机会。

**证据与限制：**该功能默认关闭，启用后可能阻止正常的第三方集成和账号登录；博客仅说明当时已向所有 Workspace 及 G Suite Basic、Business 客户提供。

[原文](https://workspaceupdates.googleblog.com/2021/04/restrict-third-party-api-access-to-sensitive-data-with-new-admin-setting.html)
