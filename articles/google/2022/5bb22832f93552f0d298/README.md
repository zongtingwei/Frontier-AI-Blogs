# Calendar Interop 支持配置多个 Exchange 角色账号

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-09-08

Calendar Interop 查询 Microsoft Exchange 用户空闲状态时，单个 Exchange 角色账号可能因短时间请求过多而达到限制。该更新允许管理员在管理控制台配置多个角色账号，以支持更多请求并提升大规模运行时的稳定性。

### 用途

适合使用 Google Calendar 与 Microsoft Exchange 互操作的组织扩展可用性，并降低单个角色账号达到请求上限的影响。

### 证据与限制

该功能仅适用于使用 Calendar Interop 的 Workspace 客户；使用 Microsoft Office 365 基本认证的组织还需在2022年10月1日前升级到 OAuth 2.0 以保留访问权限。

[原文](https://workspaceupdates.googleblog.com/2022/09/scaling-our-calendar-interop-offering.html)
