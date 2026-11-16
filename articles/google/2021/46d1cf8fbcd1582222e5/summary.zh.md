---
article_id: 46d1cf8fbcd1582222e5
source_content_hash: af43f94b220ca598fd24add6250986b23655d80efe6e98e6b14757e7c16bffa4
generated_at: '2026-11-16T11:52:39+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: af43f94b220ca598fd24
source_anchor: specify groups or organizational units (OUs) to authenticate a subset
  of your users using Google
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:39+00:00'
  source_content_hash: af43f94b220ca598fd24add6250986b23655d80efe6e98e6b14757e7c16bffa4
  reading_scope: full_text
---

# SAML Partial SSO beta：可按组织单位或组分配 SSO 配置

博客介绍，Google 推出 SAML Partial SSO 开放 beta，允许管理员将第三方身份提供者 SSO 配置分配给特定组织单位（OU）或组，而其余用户子集（如供应商或承包商）改用 Google 身份验证。此前 SSO 配置只能应用于整个域。该功能于2021年7月29日起1至3天内完成全部推出。

**阅读价值：**管理员可在 Admin console 的 Security > Settings > Set up single sign-on (SSO) with a third party iDP > Manage SSO Profile assignments 中按需为不同用户指定身份验证方式。

**证据与限制：**属于开放 beta 功能，无需注册特定 beta 项目；适用于所有 Google Workspace 和 Cloud Identity 客户。

[原文](https://workspaceupdates.googleblog.com/2021/07/saml-partial-sso-beta.html)
