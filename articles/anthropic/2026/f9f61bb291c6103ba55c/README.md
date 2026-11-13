# Claude Code 会话管理与百万 token 上下文使用指南

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-15

文章围绕 Claude Code 当时的百万 token 上下文窗口，解释上下文增长造成的性能退化，以及压缩摘要可能遗漏信息的原因。它按任务状态比较继续会话、回退、清空、压缩和子代理：新任务通常另开会话，走错方向可回退后重试，长任务可带明确重点主动压缩，只需最终结论的探索则可交给具有独立上下文的子代理。

### 用途

提供可直接用于日常编码的会话决策框架，帮助保留有用文件信息、减少失败尝试的干扰，并规划压缩和任务交接。

### 证据与限制

百万上下文并不消除性能退化，压缩仍会丢失信息；建议主要来自官方使用经验，正文没有量化不同管理方式的质量或成本收益。

[原文](https://claude.com/resources/articles/using-claude-code-session-management-and-1m-context)
