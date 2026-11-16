# Gmail API 新增设置相关端点

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-07-07

博客介绍 Gmail API 新增管理设置的端点，涵盖过滤器、转发地址与自动转发、IMAP 和 POP 设置、Send-as 别名、签名和休假回复等。开发者首次可检索和更新别名的签名、配置外部转发、通过外部服务商发送邮件的别名、在休假消息中使用 HTML，以及操作 gmail.com 账号的设置。该更新实际上取代了 Admin SDK 的 Email Settings API，后者即日弃用，2017 年 7 月 7 日完全关闭。

### 用途

开发者可据此编写脚本自动更新用户签名、按日历忙碌状态设置自动回复等；使用旧 Email Settings API 的集成可参照官方迁移指南移植到 Gmail API。

### 证据与限制

多数设置端点适用于任何 Google Apps 或 Gmail 账号，但修改 send-as 别名或转发等敏感操作仅限拥有全域权限的服务账号；即将支持邮箱受托人管理；信息基于 2016 年公告，当前 API 状态以官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2016/07/gmail-api-new-endpoints-for-settings.html)
