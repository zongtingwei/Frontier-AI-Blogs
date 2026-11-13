# 稀疏线性变换混合：更高效地解释模型计算

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章提出用稀疏线性变换混合（MOLT）替代模型的 MLP 层，以条件激活的低秩变换描述计算，并结合稀疏自编码器解释层间表征转换。初步实验中，MOLT 在 Claude 3.5 Haiku 中间层的重建误差与计算效率上优于 transcoders；另一套十八层模型实验显示其雅可比相关性更高。作者还展示了将变换标注到归因图中的方法，以及语言转换和加法计算的解释案例。

### 用途

为研究者提供替代逐特征分解的计算表示方法，可参考其混合秩设计、机制忠实度评估及归因图整合方式。

### 证据与限制

这是未完成的研究更新；重建与雅可比实验使用不同模型，部分变换仍难解释，组合表征能力尚未验证，也未证明全面优于 transcoders。

[原文](https://transformer-circuits.pub/2025/bulk-update/index.html)
