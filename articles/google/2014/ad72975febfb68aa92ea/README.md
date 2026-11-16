# 新增“用户安全管理”委派管理员权限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-07-17

博客介绍了名为“User Security Management”的新权限，委派管理员可针对特定用户强制或停用两步验证、暂时停用登录挑战、检索或撤销应用专用密码，以及检索或撤销三-legged OAuth（3LO）令牌。已有“Users”权限并能停用两步验证的委派管理员会自动获得该权限；新建自定义角色时可分别选择两项权限。

### 用途

便于组织把特定用户的安全操作交给非超级管理员，减少授予完整超级管理员权限的需要。

### 证据与限制

这是当时关于 Google Apps 管理功能的官方报告；适用于 Rapid release 和 Scheduled release，未说明各版本的额外差异。

[原文](https://workspaceupdates.googleblog.com/2014/07/new-user-security-management-privilege_17.html)
