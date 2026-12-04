# Claude Opus 5 的定价、模型控制与接口变化

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-24

博客称 Claude Opus 5 接近 Claude Fable 5 的前沿智能水平而价格减半，输入和输出每百万 token 分别为 5 和 25 美元，与 Opus 4.8 相同；它当时成为 Claude Max 默认模型及 Claude Pro 最强模型。其默认和最大上下文均为 1M token，最多输出 128K；思考默认开启，仅在不超过 high 的 effort 下可关闭，xhigh 或 max 下关闭会返回 400 并破坏为 Opus 4.8 编写的代码，effort 共五档。

### 用途

开发者可据此评估成本、上下文和输出容量，检查 effort 与 thinking 配置，并迁移受 400 错误影响的旧代码。

### 证据与限制

智能水平描述属于官方产品表述，并非博客提供的独立评测；价格、套餐地位和 Claude API、AWS、Bedrock、Google Cloud、Microsoft Foundry 等可用渠道均反映当时公告。

[原文](https://claude.com/changelog/claude-opus-5)
