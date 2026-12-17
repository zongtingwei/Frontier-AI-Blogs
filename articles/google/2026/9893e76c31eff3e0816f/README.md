# Google Workspace 来宾账号支持与非 Workspace 用户协作

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-30

博客当时宣布 Google Workspace 来宾账号正式发布，组织可邀请非 Workspace 外部用户通过 Chat 协作，并将安全与数据保护策略扩展到 Docs、Slides、Drive、Sheets 和 Meet。受邀者会在宿主域获得唯一账号并进入“Workspace Guests”组织单元，管理员可控制邀请权限、生命周期和两步验证等策略；组织保留域内数据所有权，来宾不能创建或拥有 Drive 新文件。2026 年 11 月 17 日更新称，创建来宾账号的 API 已由 Beta 转为正式可用。

### 用途

管理员可据此配置外部聊天、来宾邀请、专用组织单元及可信域名，并利用 Directory API 的 is_guest_user 字段识别来宾；user.list 默认也会包含来宾。最终用户可经私信或 Chat Space 发出邀请，外部用户通过邮件注册后协作。

### 证据与限制

仅适用于列明的 Business 和 Enterprise Starter、Standard、Plus 版本，来宾功能有限。外部 Workspace 用户和消费者 Google 账号的原有协作方式不变；启用可信域名会阻止与消费者 Google 账号协作，来宾也不会自动配置到支持自动用户配置的第三方 SAML 应用。

[原文](https://workspaceupdates.googleblog.com/2026/03/introducing-guest-accounts.html)
