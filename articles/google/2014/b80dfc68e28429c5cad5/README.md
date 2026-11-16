# OAuth 令牌审计报告提升管理员可见性与控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-11-13

博客介绍 2014 年 11 月 Google Apps 新增 OAuth 令牌审计报告，管理员可在 Admin console 的 Reports 部分和 Reports API 中查看令牌的“authorize”和“revoke”事件，此前只能查看当前令牌状态而无法访问变更日志。管理员可借此发现用户新安装的应用并通过 security tab 撤销访问，还可通过 Reports API 设置事件推送通知，并用 Directory API 撤销数据授权。

### 用途

帮助域名管理员审计第三方应用的 OAuth 授权与撤销事件、配置事件告警并按需撤销授权，提升对第三方应用访问的管控。

### 证据与限制

属 2014 年历史功能发布，路径与 API 名称以当时博客为准；访问入口为 Reports -> Audit -> Token。

[原文](https://workspaceupdates.googleblog.com/2014/11/increased-visibility-and-control-with.html)
