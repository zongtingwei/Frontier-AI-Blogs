# 开源电路追踪工具

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-29

文章介绍 Anthropic 开源的 circuit-tracer 工具，通过生成归因图，部分揭示语言模型形成特定输出的内部步骤，并提供 Neuronpedia 交互界面。研究者可生成、标注和分享图谱，也可修改特征值观察输出变化以检验假设。团队已用这些工具研究 Gemma-2-2b 与 Llama-3.2-1b 的多步推理和多语言表示，并邀请社区分析更多尚未解释的电路。

### 用途

为机制可解释性研究提供可复用工具，支持从观察归因关系进一步开展特征干预实验与协作分析。

### 证据与限制

归因图仅部分揭示模型内部过程，不能等同于完整思维记录；工具适用于受支持模型，文中示例不证明结论可直接推广至所有语言模型。

[原文](https://www.anthropic.com/research/open-source-circuit-tracing)
