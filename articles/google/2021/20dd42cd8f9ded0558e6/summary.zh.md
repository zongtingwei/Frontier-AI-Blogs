---
article_id: 20dd42cd8f9ded0558e6
source_content_hash: 967c5e16635da2d592fe35012ef9ac8ea271178be2f7c3807b2e6af6e4513d70
generated_at: '2026-11-16T11:28:05+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 967c5e16635da2d592fe
source_anchor: Right now we are auto-enrolling Google accounts that have the proper
  backup mechanisms in place
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:04+00:00'
  source_content_hash: 967c5e16635da2d592fe35012ef9ac8ea271178be2f7c3807b2e6af6e4513d70
  reading_scope: full_text
---

# Google 扩展两步验证、密码管理与令牌登录

博客介绍密码管理器、iOS 自动填充及 Google 应用内密码入口，并称每天检查 10 亿个密码的安全性。Google 当时计划在 2021 年底前为额外 1.5 亿用户自动启用两步验证，并要求 200 万 YouTube 创作者启用；同时通过手机内置安全密钥能力扩大覆盖，并推出 One Tap 与 Google Identity Services，以安全令牌为合作网站和应用提供登录。

**阅读价值：**可用于理解密码保存与填充、第二重身份验证和第三方令牌登录的分工，并参考大规模默认启用安全措施的实施条件。

**证据与限制：**1.5 亿用户是当时的计划目标；自动启用仅针对具备适当备用机制的账号，文章承认现有两步验证并不适合所有人，且未提供攻击下降的实测数据。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/making-sign-safer-and-more-convenient)
