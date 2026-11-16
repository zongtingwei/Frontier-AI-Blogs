---
article_id: 56e53d2f39c18cb3366c
source_content_hash: f77f27e0b08c0b3f4ce6c855cf6c5ffb93b237ab45d9abfde6607887ca2f8709
generated_at: '2026-11-16T11:12:15+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f77f27e0b08c0b3f4ce6
source_anchor: After training PLATO on videos of simple physical interactions, we
  found that PLATO passed the tests
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:15+00:00'
  source_content_hash: f77f27e0b08c0b3f4ce6c855cf6c5ffb93b237ab45d9abfde6607887ca2f8709
  reading_scope: full_text
---

# PLATO 以物体表征学习直觉物理

博客介绍受发展心理学启发的 PLATO：将世界表示为随时间演化的物体，并依据物体历史位置及交互预测未来。配套的 Physical Concepts 合成视频数据集用违背预期范式测试固体性、物体恒存、连续性、不变性和方向惯性；PLATO 通过测试，最少28小时视觉经验即可学习这些概念，且无需重训便通过 MIT 数据子集中的新物体测试。未采用物体表征的同等或更大“扁平”模型未通过全部测试。

**阅读价值：**该数据集可按具体物理概念评估模型，PLATO 则为研究物体归纳偏置、数据效率及未见物体泛化提供实验基线。

**证据与限制：**训练与主要测试均为有限合成视频，不能据此将 PLATO 与两个半月婴儿的视觉经验直接等量比较，也不能证明其理解真实世界物理；跨数据集结果只覆盖所用 MIT 子集。

[原文](https://deepmind.google/blog/intuitive-physics-learning-in-a-deep-learning-model-inspired-by-developmental-psychology)
