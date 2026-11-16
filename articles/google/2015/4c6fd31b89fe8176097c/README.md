# 弃用的 Google Apps Admin API 将停止服务

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-03-23

Google 宣布从 2015 年 4 月 20 日起停止已弃用的 Google Apps Admin API，依赖这些 API 的调用和应用功能届时将无法工作。官方建议迁移时改用 OAuth2，并说明 ClientLogin、AuthSub 和 OpenID 2.0 也计划在同日关闭。Email Migration API v1 和 v2 的替代方案改为 Gmail API，其中 v2 计划于 2015 年 11 月 1 日停止。

### 用途

开发者可据此盘点受影响的域管理、Drive、Calendar 和邮件迁移集成，制定 API 与授权协议迁移计划。

### 证据与限制

原文未列出完整的停用 API 与替代 API 对照表；停用日期和迁移路径属于当时官方安排，具体改造仍需参考迁移指南。

[原文](https://workspaceupdates.googleblog.com/2015/03/final-reminder-deprecated-google-apps.html)
