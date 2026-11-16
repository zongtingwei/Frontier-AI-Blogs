# SAML 应用的上下文感知访问正式可用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-09-01

Google 将 SAML 应用的 Context-Aware Access 从 Beta 升级为正式可用。管理员可依据用户、位置、设备安全状态和 IP 地址，为预集成或自定义 SAML 应用制定访问策略；策略可用于 Google 作为身份提供商的登录评估，也支持第三方 IdP 联邦到 Google Cloud Identity。

### 用途

企业可按身份、网络位置和设备状态收紧特定应用的登录条件，减少非预期访问。Beta 期间创建的策略会保留，功能默认可用，但需管理员启用策略后才影响终端用户。

### 证据与限制

该功能仅面向 G Suite Enterprise、Enterprise for Education 和 Cloud Identity Premium；基础版、商业版等列出的其他版本不可用。原文描述的是访问控制能力，没有提供实际安全效果数据。

[原文](https://workspaceupdates.googleblog.com/2020/09/context-aware-access-saml-apps-generally-available.html)
