# 面向更长会话与更多上下文的编程：Claude Opus 5.5 的成本设计

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-24

文章根据 Claude Code 的汇总使用数据指出，开发者的会话越来越依赖长时间执行和大量上下文，单次请求上下文在半年间增至原来的 2.6 倍。官方估计 Opus 5.5 在典型按 token 计费负载下比 Opus 5 节省约 40%，来源包括输入输出降价、缓存读取降价、缓存复用改善，以及部分复杂任务所需轮次减少，并建议通过缓存占比和实际任务成本验证收益。

### 用途

为编程代理成本分析提供具体拆分方法：分别检查 token 单价、缓存命中、上下文规模和完成任务所需轮次。

### 证据与限制

节省幅度是官方估计，Zeta Labs 的结果属于特定客户观察；简单任务未必减少轮次，输出更快也不等于 token 更少，不能将约 40% 套用于所有代码库或订阅方案。

[原文](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)
