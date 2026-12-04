---
article_id: d8716536654b589599ba
source_content_hash: f1348cc04da16029ddf22543254e5ae75a402d619b3824649d911b72af8f9ad7
generated_at: '2026-12-04T12:15:53+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f1348cc04da16029ddf2
source_anchor: Claude writes JavaScript that makes several tool calls in one step
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:52+00:00'
  source_content_hash: f1348cc04da16029ddf22543254e5ae75a402d619b3824649d911b72af8f9ad7
  reading_scope: full_text
---

# Claude Code 实验性 Code Mode 精简工具输出

博客介绍，当时 Claude Code 新增默认关闭的 Code Mode：Claude 编写 JavaScript，在一步内发起多个工具调用，可调用 MCP 工具、串联结果并仅返回所需内容，而非逐个请求 Bash、Read 或 Edit 并读取结果；工具调用仍可见，Ctrl+O 可查看代码。它适用于交互式终端，需 Claude 订阅或 Console 账户，支持 Opus 5.5、Sonnet 5.5、Haiku 5.5 和 Fable 5.2。试用需在 2.1.323 或更高版本设置 CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 后运行 claude；功能可能随时变更或移除。

**阅读价值：**适合将多次工具调用合并并过滤冗长输出，例如只返回 Slack 线程消息数，同时保留调用和生成代码的检查入口。

**证据与限制：**不支持云服务商、网关、HIPAA 配置或零数据保留组织，且另有文档要求；作为实验功能，其持续可用性和行为均无保证。

[原文](https://claude.com/changelog/claude-code-code-mode)
