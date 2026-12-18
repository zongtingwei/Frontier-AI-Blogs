# Google Workspace 审计日志直连 Cloud Logging

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-17

博客介绍，管理员当时可将 Gmail、Drive、Chat 等所选 Workspace 应用的审计事件近实时流式导入指定 Google Cloud 项目，在 Logs Explorer 关联查询，并通过 sinks 过滤事件或经 Pub/Sub 转发第三方 SIEM。Cloud Logging 还可配置保留期、存储区域和 CMEK；功能默认关闭，由超级管理员在 Data integrations 中开启，目标项目需启用计费。

### 用途

便于安全和 IT 团队集中关联 Workspace 与 Google Cloud 日志、控制摄入量与成本，并满足定制留存及外部威胁调查流程。

### 证据与限制

只传输开启后产生的事件，不回填历史日志；默认保留30天且摄入、存储费用由目标项目承担。当时面向 Enterprise Standard/Plus、Education Standard/Plus、Frontline Plus 和 Enterprise Essentials Plus，且不同于组织级日志共享。

[原文](https://workspaceupdates.googleblog.com/2026/12/stream-google-workspace-audit-log-events-directly-to-Google-Cloud-Logging.html)
