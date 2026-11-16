# Cloud Identity Groups API beta支持程序化管理群组

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-08-20

博客介绍新的 Cloud Identity Groups API beta，可通过 API 创建和删除 Google Groups、读取和更新群组元数据、增删成员以及修改成员角色。与此前仅向域管理员开放的 Admin SDK 群组管理不同，该 API 也允许非管理员在其权限范围内管理自己负责的群组，并继续通过网页、管理控制台或 API 操作。

### 用途

适合把群组创建、成员同步和角色调整接入业务系统，减少为单项群组任务授予完整管理员权限的需要。

### 证据与限制

功能当时处于 beta，操作仍受调用者权限和群组归属范围限制；博客未提供性能、配额或迁移兼容性数据。

[原文](https://workspaceupdates.googleblog.com/2020/08/new-api-cloud-identity-groups-google.html)
