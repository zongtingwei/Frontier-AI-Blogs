# Transformer 残差流中的特殊基方向

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-03-16

这篇摘要讨论 Transformer 残差流的坐标方向为何在实践中具有特殊意义，尽管理论上它们应与随机方向没有区别。研究暂时将这种基方向对齐现象归因于 Adam 优化器的逐维归一化，并报告排除了层归一化与有限精度浮点计算这两个候选来源。

### 用途

为研究残差流表示和坐标对齐现象提供优化器层面的参考假设，并提示区分架构性质与训练过程的影响。

### 证据与限制

输入仅包含摘要，没有实验设置或定量结果；对 Adam 的归因被明确表述为暂定结论。

[原文](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)
