# Workspace 审计日志扩展筛选与事件字段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-19

博客介绍 Workspace 审计日志四项增强：安全调查工具支持更细的 Gmail、Drive 资源筛选，包括分类标签，并增加 Gmail 操作者应用信息筛选；发送至 SecOps 的适用事件扩展应用和网络字段。AdminSDK 的 Activities.List 可按 RegionCode、OAuthClientId 筛选，分别使用 networkInfoFilter、applicationInfoFilter；发布至 AdminSDK 和 BigQuery 的事件新增 OwnerDetails，记录资源所有者类型及身份。

### 用途

管理员可按敏感内容标签、地区或应用缩小调查范围，并利用所有者信息追踪资源归属，调整日志查询与分析流程。

### 证据与限制

仅适用于具备审计日志资格许可的 Workspace，分类标签只在部分版本提供；无终端用户设置，当时两个发布轨道均为最长15天的逐步推出。SecOps 具体新增字段仅以图片列出，所给文本无法确认完整清单；Owner Type 列表中的 SHARED_DRIVE 未获进一步解释。

[原文](https://workspaceupdates.googleblog.com/2026/03/workspace-audit-logs-new-functionality.html)
