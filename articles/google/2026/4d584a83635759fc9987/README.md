# Calendar API 新增次级日历所有权转移与组织筛选能力

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

博客介绍 Calendar API 两项增强：管理员可在同一组织用户间转移指定次级日历，无需发送邮件或接收者确认；组织筛选器则可结合用户列表与 dataOwner 字段盘点归属，为次级日历随所有者生命周期变化做准备。两项功能当时面向所有 Workspace 客户，转移 API 与组织筛选器分别计划自2026年6月18日和7月6日起逐步推出，各最多15天可见。

### 用途

可用于编写组织次级日历盘点和定向转移脚本，在删除用户前检查日历归属并安排接管。

### 证据与限制

转移范围限同一组织内的次级日历；原文未说明跨组织转移或主日历支持，组织筛选器与转移 API 的推出时间也不同。

[原文](https://workspaceupdates.googleblog.com/2026/06/secondary-calendar-management-API.html)
