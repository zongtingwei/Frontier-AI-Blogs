# 自定义 OpenID Connect 单点登录配置正式开放

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-18

博客宣布自定义 OpenID Connect（OIDC）配置的单点登录正式开放，管理员可通过第三方身份提供商配置登录，由 Google 充当服务提供商。此前除 SAML 外仅支持预配置的 Microsoft Entra ID OIDC 配置；此次扩展了身份接入选择，功能默认关闭，管理员可将登录配置分配给用户群组或组织部门。

### 用途

为组织评估第三方身份提供商与 Google 服务的单点登录集成提供配置方向，并明确按群组或组织部门分配的方式。

### 证据与限制

当时适用于除 Essentials Starter 和 Workspace Individual 外的 Workspace 客户，也支持 Cloud Identity 与 Cloud Identity Premium；没有终端用户设置，文中未提供具体提供商兼容性测试或安全对比结果。

[原文](https://workspaceupdates.googleblog.com/2025/11/single-sign-on-with-custom-openid.html)
