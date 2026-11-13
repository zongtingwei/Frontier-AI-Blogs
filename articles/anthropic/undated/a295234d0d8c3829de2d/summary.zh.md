---
article_id: a295234d0d8c3829de2d
source_content_hash: 93d7e71b1c962cdf06aa8771cc550003fb9412e2c1a56e5ae2a9f06d36a81c9f
generated_at: '2026-11-13T08:02:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 836b697025bc4b
source_anchor: we allow the gradient to flow through straight-through estimator to
  all model parameters
validation: schema, Chinese text, exact source anchor, source version
---

# 模型回路研究更新：2025年1月

文章分享 Anthropic 训练稀疏自编码器与 crosscoder 的配置，采用 JumpReLU、tanh 稀疏惩罚，以及针对未激活特征的 pre-act 损失来减少失活特征。方案说明了权重和偏置初始化、数据尺度归一化、Adam 优化、梯度裁剪，以及稀疏惩罚逐步增加和训练末期学习率衰减。作者还介绍训练后规范化解码器列范数的处理，以简化特征分析。

**阅读价值：**为训练稀疏特征模型提供具体起点，尤其可参考失活特征处理、初始化激活密度、跨数据集尺度统一和损失权重调度。

**证据与限制：**作者尚未对所有设计进行充分消融，配置不代表已证明最优或普遍有效。页面修正过初始化范围，且稀疏惩罚系数同时出现约10和默认20两种说明，复现时需注意其上下文。

[原文](https://transformer-circuits.pub/2025/january-update/index.html)
