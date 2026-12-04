# MCP 工具可在后台启动长任务

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客介绍，使用支持 tasks 的 connector 时，MCP 工具调用可在统一 Claude 体验的新聊天及网页版 Claude Code 中启动后台长任务，Claude 会在任务就绪后获取结果。该功能当时在 Pro、Max 和 Ultra 正式可用，并正向 Team 和 Enterprise 组织推出。

### 用途

适合把耗时操作放到后台执行，避免等待任务完成期间阻塞当前交互，并在完成后接收结果。

### 证据与限制

需要 connector 支持 tasks；当时不适用于部分场景，包括项目线程、隐身聊天和 Claude Code 云端定时任务，Team 与 Enterprise 仍在推出中。

[原文](https://claude.com/changelog/background-mcp-tasks-come-to-claude-code-on-the-web)
