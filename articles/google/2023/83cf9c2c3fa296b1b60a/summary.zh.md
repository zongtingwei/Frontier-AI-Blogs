---
article_id: 83cf9c2c3fa296b1b60a
source_content_hash: 02188901338586a11a020f7f70dee55b22d0fef4ee7f5f59f9fb5a7eda5cbc5d
generated_at: '2026-11-16T11:27:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 02188901338586a11a02
source_anchor: automatically benefit from second factor authentication that confirms
  their identity when a suspicious sign-in is detected
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:35+00:00'
  source_content_hash: 02188901338586a11a020f7f70dee55b22d0fef4ee7f5f59f9fb5a7eda5cbc5d
  reading_scope: full_text
---

# Google 回顾身份认证演进与通行密钥方向

博客围绕白宫多因素认证研讨会，报告经常使用 Google 产品的人所持账户中，超过70%在检测到可疑登录时自动获得第二因素身份验证，并区分每次登录启用 MFA 与高风险用户保护选项。文章回顾 Operation Aurora 后的 BeyondCorp 转型、2011年推出 Google Authenticator、员工安全密钥部署及2013年加入 FIDO Alliance，并将通行密钥介绍为更易使用的 MFA 形式。

**阅读价值：**可用于梳理零信任架构与强身份认证的发展联系，并区分可疑登录触发的验证、每次登录 MFA 和面向高风险用户的保护方案。

**证据与限制：**超过70%的覆盖率仅针对经常使用产品的账户，且是可疑登录触发的保护，不等于所有登录均启用 MFA；安全密钥效果属于官方叙述，未附独立评测。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/the-past-present-and-future-of-authentication)
