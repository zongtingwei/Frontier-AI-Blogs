---
article_id: 8535cfb8cc4f4ea1f190
source_content_hash: 55d72f9dbc5a3dc389f596b5b6d86fb106034790b4c6bea2fe4be106210bc75c
generated_at: '2026-11-16T15:43:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 55d72f9dbc5a3dc389f5
source_anchor: "a base-size\n                                                  Mamba\
  \ attains 83.2% ImageNet accuracy, outperforming its supervised counter-\n     \
  \                                             part by 2.0%"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:18+00:00'
  source_content_hash: 55d72f9dbc5a3dc389f596b5b6d86fb106034790b4c6bea2fe4be106210bc75c
  reading_scope: full_text
---

# ARM：用自回归预训练增强视觉 Mamba 的技术报告

该报告提出 ARM，一种针对 Mamba 架构的自回归视觉预训练方法。方法上，报告将空间相邻的 16×16 patch 分组成更大的 cluster 作为预测单元（消融显示 64×64 cluster 即 9 个预测单元最佳），采用逐行正向顺序将 2D 图像映射为 1D 视觉序列，并设计 MambaMLP 模块：预训练时用单次扫描的单向 Mamba 层，微调时改为 4 次扫描以支持双向建模，MLP 用 SwiGLU。模型在 ImageNet-1K 上预训练（ARM-B/L 为 1600 epochs，ARM-H 为 800 epochs，输入 192×192）后微调：ARM-B 达 83.2% ImageNet Top-1，比监督训练的对应模型高 2.0%；ARM-L 达 84.5%，ARM-H 达 85.0%（384×384 输入微调后 85.5%），而监督训练的 Vim-H 在 huge 规模训练崩溃。训练效率方面，ARM-B 预训练仅需约 34 小时（8×A5000），约为 MAE 的一半。域外评测显示 ARM 在 ImageNet-A/R/Sketch 上比监督 Vim 提升 1.8%–7.4%。消融还表明：随机排列预测顺序会明显降低性能（82.5% 降至 81.5%），归一化像素配合 MSE 损失优于 dVAE 离散 token 和未归一化像素。

**阅读价值：**可用于了解如何在 Mamba/SSM 架构上做自回归视觉预训练，包括预测单元粒度、扫描顺序、解码器设计等具体消融结论，以及 MambaMLP 与 Vim 块在预训练与微调阶段的差异设计；代码在 github.com/OliverRensu/ARM。

**证据与限制：**结果主要基于 ImageNet-1K 分类及其域外变体，未涵盖检测、分割等下游任务；效率数字依赖 8×A5000 等特定硬件环境；报告为预印本（Under review），结论未经同行评审；ARM-B 在 224×224 输入下仍略低于混合架构 VMamba-B（83.2% vs 83.9%）。

[原文](https://arxiv.org/pdf/2406.07537)
