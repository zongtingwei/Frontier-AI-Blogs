# 通过规模化实现高精度差分隐私图像分类

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-06-17

博客介绍通过调整训练流程和模型架构、改善梯度行为，使 DP-SGD 能高效训练比此前预期更深的差分隐私图像分类模型。在 ε=8 下，无额外数据的 CIFAR-10 私有训练较先前工作提升约10%；用另一内部数据集预训练后再私有微调，ImageNet top-1 准确率达86.7%。博客当时还发布了 JAX 实现，供复现实验。

### 用途

可用于设计兼顾形式化隐私保证与分类精度的训练方案，并复现 CIFAR-10、ImageNet 实验或研究不同隐私预算。

### 证据与限制

结果限于所报数据集、架构、预训练条件和 ε=8 等实验设置；ImageNet 微调依赖与 ImageNet 不重叠的内部预训练数据，其他 ε 和数据集需查阅论文。

[原文](https://deepmind.google/blog/unlocking-high-accuracy-differentially-private-image-classification-through-scale)
