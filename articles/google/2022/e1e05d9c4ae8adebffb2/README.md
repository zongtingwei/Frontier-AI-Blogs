# Perceiver AR：通用长上下文自回归生成架构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-07-16

博客介绍 Perceiver AR，一种支持长上下文的自回归生成架构。它通过交叉注意力将输入序列映射到与目标 token 一一对齐的隐空间，并用掩码保证自回归性，从而将输入长度与模型深度解耦，使输入上下文可达标准 Transformer 的约 50 倍。在 ImageNet 64x64、PG-19 和 MAESTRO 等基准上，当时报告了当时最优结果；60 层、上下文 8192 的 Perceiver AR 在书级文本生成任务上胜过 42 层 Transformer-XL 且实际运行更快。

### 用途

可用于理解如何在有限算力下扩展自回归模型的上下文长度；解耦设计允许在评估时调节算力预算，并对生成顺序不敏感，适合图像、音乐等多维结构数据。

### 证据与限制

结果为博客当时在 TPUv3 上的自报评测，仅涉及图像、语言（PG-19）、音乐（MAESTRO）基准；长上下文收益在约 1B 参数规模下成立，不代表更大规模。

[原文](https://deepmind.google/blog/perceiver-ar-general-purpose-long-context-autoregressive-generation)
