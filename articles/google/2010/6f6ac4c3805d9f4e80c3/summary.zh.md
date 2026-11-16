---
article_id: 6f6ac4c3805d9f4e80c3
source_content_hash: 46517da7b0fa2813ec9aca1da0c0c4019e84cdfa17a3c3dc32b85904bd42db33
generated_at: '2026-11-16T12:46:34+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 46517da7b0fa2813ec9a
source_anchor: Google Apps now supports OAuth authorization on Google Apps APIs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:33+00:00'
  source_content_hash: 46517da7b0fa2813ec9aca1da0c0c4019e84cdfa17a3c3dc32b85904bd42db33
  reading_scope: full_text
---

# Google Apps API 新增 OAuth 授权支持

博客介绍此前 Google Apps 管理员调用 API 需用用户名和密码签署请求（ClientLogin），现开始支持 OAuth 授权。OAuth 令牌可设定作用域和过期日期，更安全且可定制，例如为 Email Migration API 生成的令牌无法访问 Provisioning API；OAuth 也是开放标准。当时支持 OAuth 的 API 包括 Provisioning、Email Migration、Admin Settings、Calendar Resource、Email Settings 和 Audit API，适用于 Premier、Education 版及 Google Apps for Government，语言仅限美式英语。

**阅读价值：**管理员和开发者可基于 OAuth 为脚本创建限定作用域的令牌，降低凭据泄露风险，替代用户名/密码的 ClientLogin 方式。

**证据与限制：**属于2010年9月的官方更新，仅列当时支持的六个 API；原文未涉及其他 API 或后续扩展情况。

[原文](https://workspaceupdates.googleblog.com/2010/09/new-oauth-support-in-google-apps-apis.html)
