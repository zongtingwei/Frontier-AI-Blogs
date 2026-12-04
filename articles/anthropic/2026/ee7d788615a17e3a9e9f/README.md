# Claude Opus 4.8 发布及开发者参数变化

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-28

博客介绍，Claude Opus 4.8（claude-opus-4-8）相较 Opus 4.7 提升编程、推理、智能体能力和实际知识工作，价格仍为每百万输入/输出 token 5/25 美元。Claude API、Amazon Bedrock 和 Google Cloud 默认上下文为 100 万 token，Microsoft Foundry 为 20 万，输出最高 12.8 万；effort 默认 high，最低可缓存提示长度降至 1,024 token。claude.ai 与 Cowork 新增面向所有方案的 effort 控件，非默认 temperature、top_p 或 top_k 仍返回 400 错误。

### 用途

开发者可据此核算调用成本、上下文与输出容量，并调整缓存、effort 和采样参数设置。

### 证据与限制

能力提升是官方更新中的定性表述，原文未给评测结果；上下文上限因平台而异，非默认采样参数会报错。

[原文](https://claude.com/changelog/claude-opus-4-8)
