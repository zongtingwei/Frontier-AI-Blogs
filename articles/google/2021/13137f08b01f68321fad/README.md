# Google Workspace 公共状态仪表板与服务状态提醒更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-19

官方当时更新了 Google Workspace 公共状态仪表板的界面，并增强 Apps outage 提醒：管理员可将中断提醒配置到 Alert Center，并通过 Alert Center API（AppsOutage 类型）获取，以便对接内部告警或工单系统。电子邮件通知改为包含结构化信息的新格式，发件地址从 workspace-noreply@google.com 改为 google-workspace-alerts-noreply@google.com。仪表板地址不变，仍支持 RSS 订阅。

### 用途

管理员可了解需执行的两项操作：在 Alert Center 中配置查看中断提醒（即使已设置邮件接收也需操作），以及按新发件地址更新邮件路由或过滤规则；开发者可使用 AppsOutage API 类型做集成。

### 证据与限制

邮件主题保持不变，但发件地址变更需手动更新过滤设置；新仪表板界面当时预计 2021 年 7 月 21 日前上线；功能无终端用户影响。

[原文](https://workspaceupdates.googleblog.com/2021/07/google-workspace-public-status-dashboard-and-service-status-alerts-updates.html)
