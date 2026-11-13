# 通过动态过滤提高网页搜索准确性与效率

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-17

文章介绍网页搜索与抓取工具的动态过滤：Claude 编写并执行代码，在内容进入上下文前筛选搜索结果，减少无关信息。官方在仅启用搜索相关工具的 Sonnet 4.6 和 Opus 4.6 测试中报告，两项基准的表现平均提高11%，输入 token 减少24%；但按价格加权的 token 成本在 Sonnet 上下降、在 Opus 上上升，因此建议使用代表性查询评估实际开销。

### 用途

为构建多步检索与资料核验代理提供实现思路，并明确区分输入 token 节省与实际费用下降，帮助设计贴近生产查询的评估。

### 证据与限制

结果来自两款模型和两项特定基准，不能保证所有查询都有相同收益；过滤代码本身会产生开销，Quora 的效果描述属于客户内部评测报告。

[原文](https://claude.com/resources/articles/improved-web-search-with-dynamic-filtering)
