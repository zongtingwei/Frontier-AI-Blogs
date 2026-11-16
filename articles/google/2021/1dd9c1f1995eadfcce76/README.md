# 新增设置可阻止第三方 API 访问 Workspace 数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-04-08

博客介绍一个可阻止所有第三方 API 访问 Google Workspace 和终端用户数据的新设置。启用后，所有 OAuth 2.0 作用域都会被拒绝，用户也不能用 Workspace 账号登录第三方应用或网站；未授权应用会显示授权错误。

### 用途

管理员可在 Security > API controls 中统一阻断不符合安全政策的第三方应用，减少其请求登录、邮件等敏感信息的机会。

### 证据与限制

该功能默认关闭，启用后可能阻止正常的第三方集成和账号登录；博客仅说明当时已向所有 Workspace 及 G Suite Basic、Business 客户提供。

[原文](https://workspaceupdates.googleblog.com/2021/04/restrict-third-party-api-access-to-sensitive-data-with-new-admin-setting.html)
