# 使用 Opus 5.5 完成一项任务需要多少成本

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-25

文章按交互轮次、缓存读取、输出与思考 token、模型选择，拆解 Claude Code 单项任务的成本。按当时 API 标价，Opus 5.5 每百万输入、输出和缓存读取 token 分别为 4、20 和 0.20 美元；典型工作负载成本降低约 40% 是结合价格与用量的官方估计。作者建议通过验证步骤、适当推理强度和上下文管理减少重试，并用 /usage 对真实任务进行比较。

### 用途

提供按任务而非仅按 token 单价评估成本的方法，可参考其用量检查项定位缓存失效、过多输出和重复执行带来的开销。

### 证据与限制

多数金额为示例计算，部分明确未计缓存写入；40% 并非统一降价幅度，提示词优化结果仅来自一个内部基准，订阅用量估值也不等于账单。

[原文](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
