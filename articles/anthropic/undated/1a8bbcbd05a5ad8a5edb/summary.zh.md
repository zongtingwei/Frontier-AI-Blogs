---
article_id: 1a8bbcbd05a5ad8a5edb
source_content_hash: f1092b701be15a832fcd16eb459d19e924b17a4e78ce57e04c4cd0c533b7f5b1
generated_at: '2026-11-13T08:16:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5879855f85d9b3
source_anchor: Our approach is to replace MLPs with a sparse mixture of linear transforms
validation: schema, Chinese text, exact source anchor, source version
---

# 稀疏线性变换混合：更高效地解释模型计算

文章提出用稀疏线性变换混合（MOLT）替代模型的 MLP 层，以条件激活的低秩变换描述计算，并结合稀疏自编码器解释层间表征转换。初步实验中，MOLT 在 Claude 3.5 Haiku 中间层的重建误差与计算效率上优于 transcoders；另一套十八层模型实验显示其雅可比相关性更高。作者还展示了将变换标注到归因图中的方法，以及语言转换和加法计算的解释案例。

**阅读价值：**为研究者提供替代逐特征分解的计算表示方法，可参考其混合秩设计、机制忠实度评估及归因图整合方式。

**证据与限制：**这是未完成的研究更新；重建与雅可比实验使用不同模型，部分变换仍难解释，组合表征能力尚未验证，也未证明全面优于 transcoders。

[原文](https://transformer-circuits.pub/2025/bulk-update/index.html)
