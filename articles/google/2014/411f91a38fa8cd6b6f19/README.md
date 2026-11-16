# Google Data API 迁移提醒：2015年4月停用旧版API

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-12-22

博客提醒开发者，Drive、Calendar及Google Apps for Work域名管理相关旧版API已陆续弃用，弃用期即将结束，自2015年4月20日起停用，之后相关调用和依赖功能将失效。官方建议迁移时一并切换到OAuth2授权，因ClientLogin、AuthSub和OpenID 2.0也已弃用并计划关闭；后续将邮件提醒仍使用弃用API的域名管理员。

### 用途

开发者和管理员可据此在4月20日截止前规划API与授权协议迁移，避免应用功能中断。

### 证据与限制

停用时间以当时官方公告为准，具体替换API需查阅文中表格与链接；文中还注明Documents List API的弃用早在2012年9月已公告。

[原文](https://workspaceupdates.googleblog.com/2014/12/reminder-to-migrate-to-updated-google.html)
