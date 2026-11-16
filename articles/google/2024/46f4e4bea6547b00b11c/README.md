# 按群组类型细分 Groups Admin 管理权限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-02-26

博客介绍 Groups Admin 角色现在可分别分配给安全群组或非安全群组。此前该角色可访问组织内所有群组；此次调整支持更细粒度地委派群组管理职责，将敏感群组的访问限制在确有需要的管理员范围内。该功能处于开放测试阶段，无需额外报名。

### 用途

管理员可通过 Admin Console 或 Cloud Identity Groups API 将群组设为安全群组，再通过相关管理界面或 API 管理群组权限。

### 证据与限制

开放测试功能仅适用于 Enterprise Standard、Enterprise Plus、Education Plus 和 Education Standard；终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/02/provision-groups-admin-role-for-specific-group-types-open-beta.html)
