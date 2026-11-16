---
article_id: 173f36f149aec887d397
source_content_hash: a5212d49145f7803acf1a20ece04965ab4854c82362d27a3eb53932a27011678
generated_at: '2026-11-16T15:44:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a5212d49145f7803acf1
source_anchor: state-of-the-art few-shot density estimation on the Omniglot dataset.
  Furthermore, we visualize the learned attention policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:56+00:00'
  source_content_hash: a5212d49145f7803acf1a20ece04965ab4854c82362d27a3eb53932a27011678
  reading_scope: full_text
---

# Few-shot Autoregressive Density Estimation：Attention PixelCNN 与 Meta PixelCNN 少样本密度估计报告

该 ICLR 2018 报告将 PixelCNN 扩展到少样本密度估计，提出两种元学习方法。Attention PixelCNN 用浅层卷积把支持集图像编码为 patch key/value 记忆，在每个像素生成步通过加性注意力查询 f_t(s, x_<t)，与全局上下文特征拼接；Meta PixelCNN 基于 MAML 式梯度自适应，用可学习的内层损失对支持集做一次梯度步后以极大似然训练。诊断实验中，仅 Attention PixelCNN 学会 ImageNet 48×48 图像水平镜像（验证集 0.90 nats/dim，基线为 2.65）。Omniglot 26×26 二值图像上，Attention PixelCNN 在 1/2/4/8-shot 均达到当时最优 NLL，4-shot 为 0.066 nats/dim（ConvDRAW 0.076），Meta PixelCNN 为 0.068；Attention PixelCNN 仅 286K 参数，10K 步训练不到一小时。Stanford Online Products 上注意力样本更能匹配支持集纹理（验证集 2.14 对 2.15 nats/dim），但似然无明显优势。

**阅读价值：**了解如何把注意力与梯度元学习嵌入自回归生成模型做少样本密度估计；报告中的 Omniglot 与自然图像实验设置、NLL 对比表和注意力可视化可作为少样本生成建模方法设计与评测的参考。

**证据与限制：**结果基于报告当时的实验设置：Omniglot 采用 45-5 字母表划分，Stanford Online Products 为 eBay 商品图；镜像任务在图像边缘仍有轻微错误；自然图像上注意力未带来似然提升，作者指出可能需要似然之外的评估准则；朴素结合注意力与元学习（Attention Meta PixelCNN 0.069）未优于单一注意力。

[原文](https://arxiv.org/pdf/1710.10304)
