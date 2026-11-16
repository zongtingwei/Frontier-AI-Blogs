# Service Settings 委派管理员默认权限范围变更

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-02-03

博客介绍 G Suite 更改了拥有 Service Settings 权限的委派管理员的默认权限范围：此前分配该权限时会默认同时勾选 Security Center 权限，现在必须明确授予 Security Center。部分委派管理员可能因此失去安全中心访问权限，需由超级管理员在 Admin console > Admin roles 中重新授权。2020年2月3日起全面上线，对最终用户无影响。

### 用途

域管理员可据此排查委派管理员失去安全中心权限的情况，并按需重新授予 Security Center 权限。

### 证据与限制

影响范围为拥有 Service Settings 权限的委派管理员；博客描述的是2020年2月的默认行为变更。

[原文](https://workspaceupdates.googleblog.com/2020/02/security-center-delegated-admin-service-settings.html)
