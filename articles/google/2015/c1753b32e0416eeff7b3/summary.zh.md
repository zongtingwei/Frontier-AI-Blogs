---
article_id: c1753b32e0416eeff7b3
source_content_hash: 55aaaadfe5b524101f5f6fe2aef0c4cefcf093aaa62418bfe65d1afdb686c5ab
generated_at: '2026-11-16T11:27:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 55aaaadfe5b524101f5f
source_anchor: Chrome will remember a “scrambled” version of your Google Account password.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:26+00:00'
  source_content_hash: 55aaaadfe5b524101f5f6fe2aef0c4cefcf093aaa62418bfe65d1afdb686c5ab
  reading_scope: full_text
---

# Password Alert：在非 Google 登录页输入账户密码时发出警告

博客介绍当时推出的免费开源 Chrome 扩展 Password Alert：安装并初始化后，浏览器保存 Google 账户密码的扰乱版本，用户在非 Google 登录页面输入该密码时便收到风险提示，以便修改密码并减少跨站复用。对于 Google for Work 客户，管理员可为所管理域统一安装扩展，并在检测到潜在问题时接收警报。

**阅读价值：**可用于了解通过密码输入行为识别钓鱼风险的机制，以及企业集中部署和接收账户风险告警的管理方式。

**证据与限制：**文中钓鱼成功率和邮件比例属于背景数据，并非扩展的防护效果测评；警告在输入密码时触发，正文未证明能阻止所有凭据泄露，也未确认当前可用性。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/protect-your-google-account-with)
