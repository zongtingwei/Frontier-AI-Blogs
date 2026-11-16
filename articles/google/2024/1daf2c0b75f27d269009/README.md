# Groups Editor 与 Groups Reader 角色正式可按群组类型配置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-12-12

博客宣布 Groups Editor 和 Groups Reader 角色正式开放，可分别用于安全群组或非安全群组。相较拥有所有群组权限的 Groups Admin，这些角色支持委派管理，并可通过条件限制对敏感群组的访问。

### 用途

适合按职责拆分群组管理权限，降低管理员直接接触全部群组和敏感群组的范围。

### 证据与限制

该功能面向符合条件的 Google Workspace Enterprise 和 Education 版本。管理员仍需通过 Cloud Identity Groups API、Admin Console 或 Admin SDK Groups API 配置群组和角色；终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/12/provision-groups-admin-role-for-specific-group-types-general-availability.html)
