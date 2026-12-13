# Claude Code 开发经验：Prompt 缓存优化实践

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-30

博客介绍 Claude Code 团队围绕 prompt caching 构建整套 harness 的经验：按静态到动态排列 prompt（静态系统提示与工具、CLAUDE.md、会话上下文、对话消息）以最大化前缀命中；通过下一条消息附加 system-reminder 传递更新信息而非修改系统提示；用 EnterPlanMode/ExitPlanMode 工具和 defer_loading 存根保持工具集稳定。compaction 复用父会话的系统提示、工具定义与历史，仅把压缩提示追加为新用户消息，从而命中缓存前缀。

### 用途

为构建长运行 agent 的开发者提供具体的缓存优化模式：前缀排序原则、避免会话中途更换模型或工具集、用子代理做模型切换、以缓存命中率作为监控指标（团队对缓存失效按事故处理），并说明这些模式已内置于 API 的 compaction 功能。

### 证据与限制

经验来自 Claude Code 在 Anthropic API 上的实践，针对其缓存的前缀匹配机制；缓存命中与成本收益的表述为团队自报，具体数值未在文中给出；博客介绍当时的产品与文档链接，实际可用性以官方文档为准。

[原文](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything)
