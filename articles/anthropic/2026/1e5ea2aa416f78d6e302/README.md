# 自定义角色可获得 Owner 管理权限

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-20

博客介绍，当时可在 Organization settings 的角色 Permissions 页启用 Owner access，使 Custom 角色所属组的成员获得完整管理权限，同时仍受该角色对模型、连接器和功能的限制。该功能在 Claude Enterprise 处于 beta，不包含仅 Primary Owner 可执行的操作；应先将 Owner 加入组，再更改其角色。

### 用途

便于企业把完整管理权限授予指定人员，同时保留模型、连接器和功能层面的治理边界。

### 证据与限制

仅限当时的 Enterprise beta，且不覆盖 Primary Owner 专属操作。管理 Identity & Access 的人员也能为自己的角色启用该权限，因此应仅授予可信人员。

[原文](https://claude.com/changelog/custom-roles-owner-access)
