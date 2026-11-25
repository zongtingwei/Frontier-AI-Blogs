# Google Workspace 发布 MCP 服务器、CLI、标准化用量层级与管理员策略

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客宣布 Workspace MCP 服务器和官方 Workspace CLI 正式可用，为 AI 代理提供受管连接 Gmail、Drive、Docs、Sheets 等应用的途径，并区别于传统 REST API 以降低 token 成本与延迟。同时推出 Standard（免费限额）和 Scaled（更高配额）两级用量层级，自2027年4月1日起对超出每日免费额度的用量计费；AI 代理自2027年2月1日起须通过 MCP 而非 REST API 访问数据。配套的 Workspace AI Tools Addendum 与管理员控制（OAuth 识别、人工确认、DLP、审计日志）用于组织层面的代理访问治理。

### 用途

开发者可据此规划从 REST API 迁移到 MCP 的改造时间表，管理员可了解如何在 Admin 控制台配置代理访问、HITL 确认规则和审计日志；超过 Standard 限额的项目需在期限前标记为内部项目或切换 Scaled 层级。

### 证据与限制

本摘要仅基于博客介绍内容，具体功能可用性、配额数字和执行日期以官方文档为准；Gmail、Drive、Calendar 先行，其他数据访问机制的层级调整在未来数月推进。

[原文](https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html)
