---
article_id: d5d2e534c08fb30822a3
source_content_hash: 26e385d69613f5b907ebf6ee90284de94ec8aed8b24a2c4f20922e92ce82ed9e
generated_at: '2026-11-16T12:53:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 26e385d69613f5b907eb
source_anchor: control access to SAML apps based on the user, the device
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:30+00:00'
  source_content_hash: 26e385d69613f5b907ebf6ee90284de94ec8aed8b24a2c4f20922e92ce82ed9e
  reading_scope: full_text
---

# Context-Aware Access 支持 SAML 应用进入 beta

博客介绍 Context-Aware Access (CAA) 推出公开 beta，管理员可基于用户、位置、设备安全状态和 IP 地址等属性为 SAML 应用创建细粒度访问策略。该功能依赖 Google 作为主身份提供方（IdP），适用于预集成或自定义 SAML 应用。与 CAA for G Suite 不同，SAML 场景仅在登录时评估上下文，会话期间不再持续评估。

**阅读价值：**帮助企业管理员限制第三方 SAML 应用的访问范围，例如仅限公司网络访问 CRM、仅限加密设备访问云存储、仅限特定国家用户访问某些应用，降低非预期访问风险。

**证据与限制：**仅限 G Suite Enterprise、G Suite Enterprise for Education、Cloud Identity Premium 和 Drive Enterprise 客户；CAA 对 SAML 仅在登录时强制执行，不能在会话过程中持续评估上下文。信息为2020年4月官方博客当时状态。

[原文](https://workspaceupdates.googleblog.com/2020/04/context-aware-access-SAML-apps-google.html)
