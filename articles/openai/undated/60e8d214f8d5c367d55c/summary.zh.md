---
article_id: 60e8d214f8d5c367d55c
source_content_hash: 2ce52974b1cb9e7dccaba4f8838dae09b589bec1190ba172c4e9b6e656960d4b
generated_at: '2026-11-13T15:10:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2ce52974b1cb9e7dccab
source_anchor: a simple type of generative flow using an invertible 1 × 1 convolution
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:15+00:00'
  source_content_hash: 2ce52974b1cb9e7dccaba4f8838dae09b589bec1190ba172c4e9b6e656960d4b
---

# Glow：带可逆1×1卷积的生成流技术报告

该报告提出 Glow，一种基于流的生成模型，每个 flow step 由 actnorm（带数据依赖初始化的逐通道仿射归一化）、可学习且可逆的 1×1 卷积（可用 LU 分解降低行列式计算成本至 O(c)）和 affine coupling 层组成，并以多尺度架构组合。报告在 CIFAR-10、ImageNet 32×32/64×64 及 LSUN 三个子集上评测，bits per dimension 均优于 RealNVP，如 CIFAR-10 上 3.35 对 3.49；消融实验显示可逆 1×1 卷积相对固定置换和通道反转可降低负对数似然并加速收敛，墙钟开销仅约 7%。在 CelebA-HQ 256×256 上，模型可生成较真实的人脸、在潜空间做线性插值，并用属性平均潜向量差（如微笑、金发、年轻、男性等二值标签）进行语义编辑；采样 256×256 图像在单张 1080 Ti 上约 130ms。

**阅读价值：**可用于了解流模型的关键组件设计（actnorm、可逆 1×1 卷积、affine coupling）及其消融证据，复现或比较图像密度估计与潜空间插值、属性编辑实验；附录给出优化超参数与可逆 1×1 卷积的简洁 Python 实现，便于工程参考。

**证据与限制：**结果基于 2018 年报告自报的基准与设置，部分定性实验使用 5-bit 图像且以降低颜色保真换取视觉质量；温度低于 1 时更高质量但改变采样分布；高分辨率训练受显存限制需每 PU minibatch 为 1 并用梯度检查点；属性编辑依赖 CelebA 二值标签且在训练后施加，报告为参考价值，不构成对其他场景的适用性保证。

[原文](https://arxiv.org/pdf/1807.03039)
