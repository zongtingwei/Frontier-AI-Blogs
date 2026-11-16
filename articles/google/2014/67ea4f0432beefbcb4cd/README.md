# 使用日历审计功能排查 Calendar 变更

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-12-11

博客介绍 Google Apps 管理员可通过 Admin Reports 中新增的 Calendar audit 功能查看 Google Calendar 内具体用户操作的详情，包括主日历的删除或新建、事件的描述/时间/名称/访客列表变更，以及通知和提醒的修改。入口为管理控制台的 Reports > Audit > Calendar，审计数据也可通过 Reports API 获取。该功能不适用于 Google Apps for Government 客户。

### 用途

管理员可据此排查事件被删除、会议室被移除或邀请人变更等不明原因的 Calendar 变更，或通过 API 自动化审计分析。

### 证据与限制

描述 2014 年当时的审计功能；仅记录 Calendar 内的用户操作，政府版客户不可用。

[原文](https://workspaceupdates.googleblog.com/2014/12/easy-troubleshooting-using-calendar.html)
