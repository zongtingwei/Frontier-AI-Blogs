# Admin console 推出 Gemini Notebook 全面审计日志

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-03

Google Workspace 管理员现可在 Admin console 中访问 Gemini Notebook 的全面审计日志，涵盖笔记本可见性、用户身份、IP 地址和资源上下文等多类用户操作。日志可在安全调查工具和审计与调查工具中查看，也可导出至 BigQuery（默认关闭，需手动开启）。博客指出：审计日志存储遵循标准 Workspace 区域路由策略，但 Gemini Notebook 用户数据（笔记本、来源、聊天记录）为全球存储，暂不支持数据区域化。该功能2026年9月3日起逐步推出，面向可使用相关调查工具的客户。

### 用途

帮助管理员审计组织内 Gemini Notebook 使用情况与数据访问，用于合规审查、了解协作模式和保护公司数据。

### 证据与限制

仅限能使用安全调查工具和审计与调查工具的 Workspace 客户；BigQuery 导出默认禁用；Gemini Notebook 用户数据不支持数据区域化。

[原文](https://workspaceupdates.googleblog.com/2026/08/introducing-comprehensive-audit-logs-for-Gemini-Notebook-in-the-Workspace-Admin-console.html)
