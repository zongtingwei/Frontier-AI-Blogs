# Claude Managed Agents 支持自动权限策略

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-10

博客介绍，当时 `auto` 权限策略可让 Claude Managed Agents 继续处理常规工作，并在服务器无法决定时暂停；服务器会评估每次 agent 或 MCP 工具调用，选择执行、拒绝或等待用户批准，工具使用事件也会报告评估结果。`ant` CLI 1.32.0 版新增 `ant beta:sessions connect`，可实时跟随会话、发送消息并允许或拒绝等待中的工具调用；传入 `--web` 可在本地打开 Console 会话查看器。

### 用途

适合减少常规工具调用的人工干预，同时保留服务器不确定时的审批入口和终端实时接管能力。

### 证据与限制

自动策略并非一律放行，服务器可拒绝或暂停调用；会话连接命令处于 beta，且博客未提供权限判断准确性评测。

[原文](https://claude.com/changelog/managed-agents-auto-permission-policy)
