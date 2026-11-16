# 第三方应用可按选定 API 权限范围配置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-12-03

该功能此前处于开放测试阶段，现已正式普遍可用。管理员可以把第三方应用限制在指定的 OAuth 2.0 Google API scopes，例如 Drive 或 Gmail，防止应用未来请求新增 scopes 时未经管理员同意获得额外访问权限，从而把数据访问限制在管理员认为必要的范围内。

### 用途

管理员可在 Admin console 的 Security > API Controls > App Access Controls 中按应用配置访问范围，适用于所有 Google Workspace 客户及 Cloud Identity Free 和 Premium 客户。

### 证据与限制

该功能控制的是应用请求的 API 权限范围，不能据此推断应用本身的安全性、数据处理方式或业务结果；文中还说明分批发布期间功能可见性最长可能需要 15 天。

[原文](https://workspaceupdates.googleblog.com/2024/12/configure-third-party-apps-by-select-api-scopes-general-availability.html)
