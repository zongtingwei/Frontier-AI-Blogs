---
article_id: 0bf83365eeef6fc4df6c
source_content_hash: c2cabff4a35e40270c476517beebd2fd6382483961d275d80fb5773f65e17273
generated_at: '2026-12-04T12:16:04+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c2cabff4a35e40270c47
source_anchor: A task on a remote server keeps running after you exit
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:04+00:00'
  source_content_hash: c2cabff4a35e40270c476517beebd2fd6382483961d275d80fb5773f65e17273
  reading_scope: full_text
---

# Claude Code 支持 MCP 长任务后台运行

博客介绍，当 MCP server 将工具调用作为 task 运行时，报告导出或构建等长任务会立即转入后台，Claude Code 可继续当前会话，并在任务结束后取回结果；用户可通过 `/tasks` 查看和停止任务。远程服务器上的任务在用户退出后仍继续运行，恢复同一会话可再次接续。MCP tasks 当时仅在 Claude Code 终端公开测试，要求服务器支持该功能并以 protocol revision 2026-07-28 连接；VS Code 和桌面应用尚不支持，如需 Claude 等待任务完成，可设置 `CLAUDE_CODE_DISABLE_MCP_TASK_BACKGROUND`。

**阅读价值：**适合把耗时导出和构建交给支持任务的 MCP server，同时继续其他工作，并统一查看、停止或恢复远程长任务。

**证据与限制：**当时仅终端公开测试，VS Code 和桌面应用不可用，且依赖服务器支持和指定协议版本；需要同步等待时必须通过环境变量关闭后台运行。

[原文](https://claude.com/changelog/claude-code-mcp-tasks)
