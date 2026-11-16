---
article_id: df4cd742da089df8b339
source_content_hash: 01fa10dc33acc3560778580b60a271f1ca1511b1b7ee2a07e1e18f32cdd9c278
generated_at: '2026-11-16T11:06:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 01fa10dc33acc3560778
source_anchor: the same network performed much worse in the 'extrapolation' regime
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:20+00:00'
  source_content_hash: 01fa10dc33acc3560778580b60a271f1ca1511b1b7ee2a07e1e18f32cdd9c278
  reading_scope: full_text
---

# 测量神经网络的抽象推理能力

博客介绍DeepMind借鉴人类IQ测试中的矩阵题构建抽象推理数据集生成器，通过约束训练集与测试集可用的抽象因子（如'递进'关系应用于颜色还是尺寸）来系统评估模型的泛化。表现最好的WReN架构在同分布设置下绝对性能超过75%，在插值和已知关系的新组合下泛化较好，但在外推和全新属性上明显变差；同时预测答案'理由'的模型泛化更佳。

**阅读价值：**提供了评估神经网络抽象推理与泛化的实验范式和公开数据集，可用于设计泛化测试和对比不同架构在插值、外推等泛化机制下的表现。

**证据与限制：**结论来自特定矩阵型合成任务的实验，网络在几乎所有外推和陌生属性情形下表现差；博客明确表示不宜对泛化能力作普遍性结论。

[原文](https://deepmind.google/blog/measuring-abstract-reasoning-in-neural-networks)
