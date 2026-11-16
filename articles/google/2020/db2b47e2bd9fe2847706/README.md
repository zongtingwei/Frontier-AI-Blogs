# 服务账号可免域范围委派使用 Google Groups API

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-08-27

博客介绍，服务账号现在可以直接访问 Groups API，无需域范围委派和管理员模拟。管理员可通过 Admin SDK 角色 API 或管理控制台为服务账号分配管理员角色，并以客户级别管理群组；服务账号也可凭群组所有者或群组经理（非管理员）角色通过 Cloud Identity Groups API 管理群组。审计日志会准确显示服务账号为操作者。

### 用途

开发者可用服务账号自动化群组管理和业务应用接入，并减少过宽权限及难以解释的审计记录。

### 证据与限制

功能要求为服务账号配置适当角色；博客说明的是 G Suite 当时的 API 能力，不代表所有业务流程都无需额外权限配置。

[原文](https://workspaceupdates.googleblog.com/2020/08/use-service-accounts-google-groups-without-domain-wide-delegation.html)
