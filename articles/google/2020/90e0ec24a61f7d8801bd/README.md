# Google Chat 审计日志新增事件类型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-10-27

博客宣布 Google Chat 审计日志新增若干用户事件记录，包括邀请发送、消息编辑、附件上传、附件下载、房间成员添加和移除。同时扩展了每条日志的字段，如消息 ID、房间 ID 与名称、附件名称与哈希、外部房间、房间历史设置、收件人和附件 URL。这些附加字段仅可通过 Reports API 或安全调查工具获取。

### 用途

管理员可据此在域内审计聊天使用情况，并了解附加字段需通过 API 或安全调查工具访问，管理控制台默认提供该功能。

### 证据与限制

为当时发布说明，2020 年 10 月 27 日起逐步推出；不适用于 Workspace Essentials 和 Enterprise Essentials 版本，附加字段的获取渠道有明确限制。

[原文](https://workspaceupdates.googleblog.com/2020/10/new-events-in-google-chat-audit-logs.html)
