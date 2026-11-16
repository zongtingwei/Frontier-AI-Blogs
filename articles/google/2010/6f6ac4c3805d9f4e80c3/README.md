# Google Apps API 新增 OAuth 授权支持

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2010.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2010-09-27

博客介绍此前 Google Apps 管理员调用 API 需用用户名和密码签署请求（ClientLogin），现开始支持 OAuth 授权。OAuth 令牌可设定作用域和过期日期，更安全且可定制，例如为 Email Migration API 生成的令牌无法访问 Provisioning API；OAuth 也是开放标准。当时支持 OAuth 的 API 包括 Provisioning、Email Migration、Admin Settings、Calendar Resource、Email Settings 和 Audit API，适用于 Premier、Education 版及 Google Apps for Government，语言仅限美式英语。

### 用途

管理员和开发者可基于 OAuth 为脚本创建限定作用域的令牌，降低凭据泄露风险，替代用户名/密码的 ClientLogin 方式。

### 证据与限制

属于2010年9月的官方更新，仅列当时支持的六个 API；原文未涉及其他 API 或后续扩展情况。

[原文](https://workspaceupdates.googleblog.com/2010/09/new-oauth-support-in-google-apps-apis.html)
