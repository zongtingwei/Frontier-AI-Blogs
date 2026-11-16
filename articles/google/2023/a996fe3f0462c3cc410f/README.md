# Directory Sync 同步 Azure Active Directory 用户和群组

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-07-26

Google Workspace 管理员可使用 Directory Sync 将 Azure Active Directory 中的用户和群组同步到 Google Cloud Directory，作为 Google Cloud Directory Sync 的替代方案，无需管理本地硬件和部署。该功能处于开放测试阶段，无需报名；每个管理员最多可添加一个 Azure Directory 连接，并且 Microsoft Azure Active Directory 端需要全局管理员权限。

### 用途

适合希望把 Azure 中的身份和群组数据同步到 Workspace、同时减少本地同步基础设施维护的组织；管理员还可以使用新的 Directory Sync 管理员角色委派管理工作。

### 证据与限制

博客介绍的是开放测试版，功能是否适合组织需结合其特性自行判断；每个管理员最多一个 Azure Directory 连接；Azure 端必须具备 Global Administrator 权限；当时向 Rapid Release 和 Scheduled Release 域完整推出需 1 至 3 天；终端用户无操作影响。

[原文](https://workspaceupdates.googleblog.com/2023/07/sync-azure-active-directory-users-groups-using-directory-sync.html)
