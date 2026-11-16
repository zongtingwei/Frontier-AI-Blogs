# Google Groups 锁定功能正式推出，限制群组敏感变更

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-30

博客宣布 Google Groups 的“Locked”标签正式推出，用于限制群组名称、邮箱、成员及角色等变更，帮助通过 Entra ID 等外部系统同步群组的管理员减少数据不一致。锁定默认限制群组所有者和管理者等终端用户，指定管理员仍可修改；管理员还可通过附带条件的 Group Editor 角色进一步限制权限，并通过管理控制台或 Cloud Identity Groups API 执行锁定。

### 用途

可用于规划外部身份系统同步群组和敏感群组的变更权限，区分普通群组管理权限与锁定群组管理权限。

### 证据与限制

锁定不影响访问与内容审核设置，也不阻止已有成员到期规则移除成员；当时适用于 Enterprise Standard、Plus、Enterprise Essentials Plus、Education Standard、Plus 及 Cloud Identity Premium。

[原文](https://workspaceupdates.googleblog.com/2025/06/locked-google-groups-generally-available.html)
