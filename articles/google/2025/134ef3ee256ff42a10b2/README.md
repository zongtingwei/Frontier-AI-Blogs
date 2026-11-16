# Google Chat 扩展用量报告 API 与审计日志字段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-21

博客介绍通过 Admin SDK Reports API 开放 Google Chat 的 customerUsageReports.get 和 userUsageReports.get，便于将用量数据接入自定义仪表盘；多数指标支持1、7和28天周期。审计日志及安全调查工具新增会话归属、会话类型、消息类型、附件状态四个字段，以及“Conversation Read”事件：用户打开会话并阅读至少一条未读消息时记录。当时新的报告 API 指标已向所有 Workspace 客户开放。

### 用途

管理员和开发者可据此构建 Chat 使用分析报表，并利用会话归属、消息形式及阅读事件补充审计上下文。

### 证据与限制

所给文本未包含提及的指标表，无法核实完整指标清单；安全调查工具仅面向 Enterprise Standard/Plus、Education Standard/Plus、Enterprise Essentials Plus、Frontline Standard 及 Cloud Identity Premium 客户。

[原文](https://workspaceupdates.googleblog.com/2025/02/chat-usage-analytics-updates.html)
