# 模型回路研究更新：2025年1月

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章分享 Anthropic 训练稀疏自编码器与 crosscoder 的配置，采用 JumpReLU、tanh 稀疏惩罚，以及针对未激活特征的 pre-act 损失来减少失活特征。方案说明了权重和偏置初始化、数据尺度归一化、Adam 优化、梯度裁剪，以及稀疏惩罚逐步增加和训练末期学习率衰减。作者还介绍训练后规范化解码器列范数的处理，以简化特征分析。

### 用途

为训练稀疏特征模型提供具体起点，尤其可参考失活特征处理、初始化激活密度、跨数据集尺度统一和损失权重调度。

### 证据与限制

作者尚未对所有设计进行充分消融，配置不代表已证明最优或普遍有效。页面修正过初始化范围，且稀疏惩罚系数同时出现约10和默认20两种说明，复现时需注意其上下文。

[原文](https://transformer-circuits.pub/2025/january-update/index.html)
