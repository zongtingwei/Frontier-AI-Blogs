---
article_id: 1f2c76198dd566a2cf60
source_content_hash: fa0be3a9241d19877b87fa942c6a36c61957e83eeb443d4ede787af01adaffcf
generated_at: '2026-11-16T12:57:22+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fa0be3a9241d19877b87
source_anchor: Starting this week the existing Admin console URL
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:21+00:00'
  source_content_hash: fa0be3a9241d19877b87fa942c6a36c61957e83eeb443d4ede787af01adaffcf
  reading_scope: full_text
---

# 管理员控制台网址改为登录地址

博客介绍，原有 Admin console 网址将重定向到 accounts.google.com 的登录网址。对启用 SSO 且未设置网络掩码的域名，只有超级管理员可以使用 Google 密码登录，非超级管理员会被转到已配置的 SSO 登录页。

**阅读价值：**管理员可据此更新书签、登录说明和 SSO 流程，避免用户继续依赖旧网址。

**证据与限制：**适用于 Google Apps for Business、Education 和 Government；这是当时的迁移说明，未说明后续网址或登录政策。

[原文](https://workspaceupdates.googleblog.com/2013/06/new-url-for-admin-console.html)
