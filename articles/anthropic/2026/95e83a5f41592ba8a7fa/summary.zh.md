---
article_id: 95e83a5f41592ba8a7fa
source_content_hash: 58666400bb87a9e1e8d50e1826d1da790aeb5a1464fa3cfc10eea628cc154c30
generated_at: '2026-12-04T12:18:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 58666400bb87a9e1e8d5
source_anchor: Per-message effort works on Claude Fable 5.1, Claude Mythos 5.1, and
  Claude Opus 5 on the Claude API.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:14+00:00'
  source_content_hash: 58666400bb87a9e1e8d50e1826d1da790aeb5a1464fa3cfc10eea628cc154c30
  reading_scope: full_text
---

# Claude API 新增长对话中途调整 effort 与系统消息控制功能

博客介绍 Claude 平台的三个 beta 功能：通过在消息中加入含 output_config.effort 的系统消息，可在长对话中途更改后续轮次的 effort 并保留 prompt 缓存；设置 clear_at 为 next_user_message 可让系统消息仅在当前轮渲染，之后留在历史且不计 token 成本；将 thinking.display 设为 updates 可展示 Claude 在工具调用之间写的简短进度说明。对应的 beta 标头分别为 mid-conversation-output-config-2026-07-01、mid-conversation-system-clear-at-2026-08-21 和 thinking-display-updates-2026-08-18。

**阅读价值：**开发长对话或 agent 应用时，可按轮次动态调整 effort、注入仅单轮生效的系统指令，并向终端用户展示工作进度，同时控制 token 成本与缓存。

**证据与限制：**三个功能均为 beta，通过 beta 标头启用；按消息设置 effort 当时仅支持 Claude API 上的 Claude Fable 5.1、Claude Mythos 5.1 和 Claude Opus 5。

[原文](https://claude.com/changelog/mid-conversation-effort-and-system-context)
