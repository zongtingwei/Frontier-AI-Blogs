# Google Calendar 审计日志改进：自诊 ICS 相关问题

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-05-22

博客介绍 Google Calendar 审计日志新增针对第三方系统（如 Microsoft Exchange、IBM Notes）发起的日历变更的记录字段，包括发件人地址、可用于 Gmail 审计日志的消息 ID、发送方系统（如 Microsoft Exchange Server 2013）和收件人。管理员可在 API Kind 字段筛选 Gmail ICS Parser 查看全部第三方变更。

### 用途

管理员可在 Admin 控制台 Reports > Calendar 中自行排查第三方日历邀请来源问题，无需依赖 G Suite 支持团队。

### 证据与限制

功能仅面向管理员，适用于通过带 ICS 附件邮件的第三方系统发起的日历变更。

[原文](https://workspaceupdates.googleblog.com/2018/05/self-diagnose-ics-related-issues-with.html)
