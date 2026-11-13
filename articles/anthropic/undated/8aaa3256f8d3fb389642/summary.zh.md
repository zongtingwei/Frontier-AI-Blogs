---
article_id: 8aaa3256f8d3fb389642
source_content_hash: 600cc2245d84c8dd0bb543262972978b652802915fa6138733bc83348d68c930
generated_at: '2026-11-13T08:05:21+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 331f57ef9e3257
source_anchor: The exercises go through writing down individual weights for attention
  heads, in order to implement algorithms.
validation: schema, Chinese text, exact source anchor, source version
---

# Transformer 电路练习题

这组配套练习通过手写注意力头权重，帮助读者把 Transformer 算法理解落实到具体参数。内容从查询、键、值和输出矩阵的作用出发，讨论低秩矩阵、跨层信息传递，以及两个前一词元注意力头如何组合出跨两个词元的复制行为。后续练习构造基于位置指针运算和前序内容复制的两种归纳头机制，并给出解答说明。

**阅读价值：**可用于自学或课程练习，通过矩阵构造检查对残差流、注意力头组合及归纳机制的理解是否具体而完整。

**证据与限制：**练习采用指定维度、基向量和位置编码假设；部分构造不适用于位置信息无法进入值投影的机制，不能直接视为所有训练模型的实际电路。

[原文](https://transformer-circuits.pub/2021/exercises/index.html)
