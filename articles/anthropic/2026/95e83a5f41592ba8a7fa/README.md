# Claude API 新增长对话中途调整 effort 与系统消息控制功能

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-01

博客介绍 Claude 平台的三个 beta 功能：通过在消息中加入含 output_config.effort 的系统消息，可在长对话中途更改后续轮次的 effort 并保留 prompt 缓存；设置 clear_at 为 next_user_message 可让系统消息仅在当前轮渲染，之后留在历史且不计 token 成本；将 thinking.display 设为 updates 可展示 Claude 在工具调用之间写的简短进度说明。对应的 beta 标头分别为 mid-conversation-output-config-2026-07-01、mid-conversation-system-clear-at-2026-08-21 和 thinking-display-updates-2026-08-18。

### 用途

开发长对话或 agent 应用时，可按轮次动态调整 effort、注入仅单轮生效的系统指令，并向终端用户展示工作进度，同时控制 token 成本与缓存。

### 证据与限制

三个功能均为 beta，通过 beta 标头启用；按消息设置 effort 当时仅支持 Claude API 上的 Claude Fable 5.1、Claude Mythos 5.1 和 Claude Opus 5。

[原文](https://claude.com/changelog/mid-conversation-effort-and-system-context)
