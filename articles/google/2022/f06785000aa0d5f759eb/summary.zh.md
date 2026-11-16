---
article_id: f06785000aa0d5f759eb
source_content_hash: 04591d0a12d5459db2a3ce9201ead9fe166935b0fee8926e94c0c10f0103b0ea
generated_at: '2026-11-16T11:12:15+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 04591d0a12d5459db2a3
source_anchor: Our work investigates this phenomenon and proposes a series of simple
  modifications to both
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:14+00:00'
  source_content_hash: 04591d0a12d5459db2a3ce9201ead9fe166935b0fee8926e94c0c10f0103b0ea
  reading_scope: full_text
---

# 通过规模化实现高精度差分隐私图像分类

博客介绍通过调整训练流程和模型架构、改善梯度行为，使 DP-SGD 能高效训练比此前预期更深的差分隐私图像分类模型。在 ε=8 下，无额外数据的 CIFAR-10 私有训练较先前工作提升约10%；用另一内部数据集预训练后再私有微调，ImageNet top-1 准确率达86.7%。博客当时还发布了 JAX 实现，供复现实验。

**阅读价值：**可用于设计兼顾形式化隐私保证与分类精度的训练方案，并复现 CIFAR-10、ImageNet 实验或研究不同隐私预算。

**证据与限制：**结果限于所报数据集、架构、预训练条件和 ε=8 等实验设置；ImageNet 微调依赖与 ImageNet 不重叠的内部预训练数据，其他 ε 和数据集需查阅论文。

[原文](https://deepmind.google/blog/unlocking-high-accuracy-differentially-private-image-classification-through-scale)
