---
article_id: a9f38d166595423fd975
source_content_hash: 202a1cc374fc04369fd7b8ea9d4c622fb546eed9e55d9bd23f241e0fa6847682
generated_at: '2026-11-16T12:45:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 202a1cc374fc04369fd7
source_anchor: enters their Google password into any site other than an authentic
  Google sign-in page
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:01+00:00'
  source_content_hash: 202a1cc374fc04369fd7b8ea9d4c622fb546eed9e55d9bd23f241e0fa6847682
  reading_scope: full_text
---

# Password Alert 扩展帮助保护 Google 账户免受钓鱼攻击

博客宣布推出开源 Chrome 扩展 Password Alert：当员工在非真实的 Google 登录页面（accounts.google.com）输入 Google 密码时会收到要求更改密码的邮件通知。管理员还可部署一个 App Engine 应用，在员工向非 Google 网站输入密码时进行审计、通知管理员，并可强制这些员工更改密码。扩展可部署给域内全部或部分成员。

**阅读价值：**管理员可参考 Help Center 中的部署指南评估为域启用密码钓鱼防护的选项与要求。

**证据与限制：**为2015年发布说明，功能针对当时 Chrome 环境，实际部署需按当时 Help Center 的选项和要求执行。

[原文](https://workspaceupdates.googleblog.com/2015/04/protect-google-and-google-apps-accounts.html)
