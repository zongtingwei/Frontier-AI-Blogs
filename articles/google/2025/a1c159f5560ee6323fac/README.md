# 情境感知访问策略扩展至使用 OpenID Connect 的应用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-26

博客介绍管理员可将情境感知访问（CAA）策略应用于使用 Google 登录认证的 OpenID Connect（OIDC）应用，通过单一设置默认覆盖全部此类应用，并在组织单位层级配置。策略依据用户身份、位置、设备安全状态及 IP 地址控制访问，适用于个人与受管理设备；管理员可先使用监控模式评估用户影响，再启用实际限制。

### 用途

可作为统一管理内部及第三方 OIDC 应用访问条件的配置参考，并利用监控模式预估策略对用户登录的影响。

### 证据与限制

当时不支持对单个 OIDC 应用分别设置访问控制，覆盖范围不能泛化为所有 OAuth 应用或所有登录方式。功能仅面向原文列出的 Workspace 版本及 Cloud Identity Premium，自2025年8月26日起延长推出，可能超过15天；原文未提供安全效果评测。

[原文](https://workspaceupdates.googleblog.com/2025/08/context-aware-access-openid-connect-apps.html)
