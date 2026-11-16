# 外部目录共享设置将扩展到 CardDAV 和 Contacts API v3

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-08-22

博客介绍自2016年9月26日起，Google 将把已上线的 External Directory Sharing 管理控制台设置扩展到 Google CardDAV API 和 Google Contacts API v3（此前已应用于 Google People API）。若设置为“Only public data”，这些 API 将不再返回域目录数据或返回403错误；iOS Mail/Contacts 的全局地址列表、相关 Apps Script 和第三方 Marketplace 应用可能受影响。Gmail、Drive、Calendar 等 iOS 应用、Google Apps Sync for Outlook、Google Sync 及 Admin SDK 不受影响。

### 用途

帮助 Google Apps 管理员评估目录数据访问策略变更对使用 CardDAV、Contacts API v3 的客户端（含移动应用、脚本、Marketplace 应用）的影响，并从管理控制台的 Contacts 高级设置中调整该选项。

### 证据与限制

为当时 Google Apps 官方更新公告，仅描述2016年该设置的行为与影响范围，不适用于当前产品状态。

[原文](https://workspaceupdates.googleblog.com/2016/08/external-directory-sharing-controls-will-now-include-carddav-and-contacts-apis.html)
