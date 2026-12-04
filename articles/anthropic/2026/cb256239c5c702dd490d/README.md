# Claude Code 分叉子代理继承对话上下文

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-13

博客介绍，Claude Code 默认启用分叉，以 `subagent_type: "fork"` 启动的子代理会继承完整对话及提示词缓存，而非从空白上下文开始。在交互会话中，非 teammate 的代理生成任务也默认后台运行，用户可继续工作。

### 用途

分叉适合让子代理利用既有讨论和缓存，后台运行则可减少交互任务对主流程的阻塞。

### 证据与限制

完整上下文继承仅针对 fork 类型；默认后台运行的描述限定于交互会话中的非 teammate 代理。

[原文](https://claude.com/changelog/claude-code-subagent-forking)
