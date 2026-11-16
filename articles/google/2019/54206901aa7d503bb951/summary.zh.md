---
article_id: 54206901aa7d503bb951
source_content_hash: 79db5246eac1d41aeac72b202bc10170c7562e4269ba3740dcbe10432a545877
generated_at: '2026-11-16T12:42:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 79db5246eac1d41aeac7
source_anchor: 2-Step Verification, an extra verification step that automatically
  requests verification when certain conditions are met
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:19+00:00'
  source_content_hash: 79db5246eac1d41aeac72b202bc10170c7562e4269ba3740dcbe10432a545877
  reading_scope: full_text
---

# 第三方身份提供商场景下支持 Google 两步验证与基于风险的登录质询

博客介绍当时使用第三方身份提供商（SSO）的组织可启用两项 Google 安全功能：两步验证（2-Step Verification），在特定条件（如新设备或新浏览器登录）下自动要求额外验证；基于风险的登录质询（risk-based login challenges），分析用户访问模式并评估恶意攻击风险，在行为可疑时提出额外验证。管理员可在 Admin console > Security > Login challenges > Post-SSO verification 中配置，可仅对特定用户强制执行，且对主要访问 Google 资源的用户不额外收费。功能于 2019 年 9 月 26 日起逐步推出，默认关闭，可在 OU 层级启用，适用于所有 G Suite 和 Cloud Identity 版本。

**阅读价值：**管理员可结合第三方 SSO 加强账号保护，并有选择地仅对访问敏感信息的用户强制 Google 两步验证，无需额外费用。

**证据与限制：**默认关闭，需管理员在 OU 层级主动启用；对第三方 IdP 用户而言是在完成 SSO 登录后再完成 Google 验证步骤；内容反映 2019 年发布时状态。

[原文](https://workspaceupdates.googleblog.com/2019/09/use-google-2-step-verification-with-3rd-party-identity.html)
