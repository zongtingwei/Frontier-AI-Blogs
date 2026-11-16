# Google Calendar Interop 需改用 OAuth 2.0 连接 Microsoft Exchange Online

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-06-23

博客介绍 Google 为 Calendar Interop 与 Microsoft Exchange Online（Microsoft 365）的同步启用 OAuth 2.0 认证支持。因微软计划于2020年10月13日停止支持 Basic Authentication 访问 Exchange Online，使用该功能的客户需在10月13日前在 Admin console 中设置 OAuth 2.0，否则互操作会中断；该变更不影响本地部署的 Exchange。功能自2020年6月23日起逐步推出，对所有 G Suite 客户可用，最终用户功能无变化。

### 用途

提示使用 Calendar Interop 的管理员需手动迁移认证方式的具体期限与设置路径，避免日程同步中断。

### 证据与限制

截止日期与认证要求基于微软当时的公告；仅涉及 Exchange Online，不涉及本地 Exchange。

[原文](https://workspaceupdates.googleblog.com/2020/06/google-calendar-interop-oauth-exchange-online.html)
