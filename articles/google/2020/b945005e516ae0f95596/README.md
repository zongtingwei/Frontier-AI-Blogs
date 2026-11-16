# 安全群组测试版用于权限与访问控制管理

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-09-03

Google 开放安全群组 Beta，可为现有 Google Group 添加安全标签，以区分邮件列表群组，并用于权限和访问控制管理。被标记后，外部群组和非安全群组不能加入安全群组，安全标签也不能移除；官方当时还计划提供更细粒度的管理员角色。

### 用途

管理员可用安全标签识别需要审计和监控的访问控制群组，减少依赖命名约定的管理方式。群组可通过 Cloud Identity Groups API、Admin SDK Groups API 或 Admin console 管理。

### 证据与限制

原文说明功能当时处于 Beta，未来的细粒度管理员角色尚未推出。没有终端用户设置，且限制和保证仅针对文中描述的群组类型。

[原文](https://workspaceupdates.googleblog.com/2020/09/security-groups-beta.html)
