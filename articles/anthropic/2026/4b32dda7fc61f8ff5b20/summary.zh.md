---
article_id: 4b32dda7fc61f8ff5b20
source_content_hash: 4a2392b40c130832dab039d1d4c7c00dbc094b2cbda4431d2a1f9b6f840be294
generated_at: '2026-12-04T12:16:18+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4a2392b40c130832dab0
source_anchor: Background tasks are generally available on Pro, Max, and Ultra plans
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:18+00:00'
  source_content_hash: 4a2392b40c130832dab039d1d4c7c00dbc094b2cbda4431d2a1f9b6f840be294
  reading_scope: full_text
---

# MCP 工具可在后台启动长任务

博客介绍，使用支持 tasks 的 connector 时，MCP 工具调用可在统一 Claude 体验的新聊天及网页版 Claude Code 中启动后台长任务，Claude 会在任务就绪后获取结果。该功能当时在 Pro、Max 和 Ultra 正式可用，并正向 Team 和 Enterprise 组织推出。

**阅读价值：**适合把耗时操作放到后台执行，避免等待任务完成期间阻塞当前交互，并在完成后接收结果。

**证据与限制：**需要 connector 支持 tasks；当时不适用于部分场景，包括项目线程、隐身聊天和 Claude Code 云端定时任务，Team 与 Enterprise 仍在推出中。

[原文](https://claude.com/changelog/background-mcp-tasks-come-to-claude-code-on-the-web)
