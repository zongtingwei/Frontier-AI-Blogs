---
article_id: fb85be717b34938f501f
source_content_hash: 49f8647b48b8bdedab322a8acf4dffe24e822476e06877b79a99c5259775aaa5
generated_at: '2026-11-13T15:46:57+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 49f8647b48b8bdedab32
source_anchor: Our reparameterization is inspired by batch normalization but does
  not
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:57+00:00'
  source_content_hash: 49f8647b48b8bdedab322a8acf4dffe24e822476e06877b79a99c5259775aaa5
---

# 权重归一化：通过分离长度与方向加速神经网络训练

报告提出权重归一化，将权重写为 w=g·v/||v||，分别学习尺度与方向，通过梯度缩放和投影改善优化条件；该方法不依赖批内样本统计，并提出单批数据初始化及仅减均值的批归一化组合。实验覆盖图像分类、卷积 VAE、循环生成模型 DRAW 和 Atari DQN：CIFAR-10 无数据增强实验训练200轮后，单独权重归一化、标准参数化和批归一化的测试错误率分别为8.46%、8.43%和8.05%，组合方法降至7.31%；当时实现中，批归一化增加约16%的训练耗时，权重归一化未见明显额外耗时。卷积 VAE 的测试似然下界及跨初始化稳定性改善，DRAW 收敛加快，DQN 在四款游戏中的三款取得更高最大评估分数，但这些结果并不说明单独权重归一化必然提高分类精度，DRAW 的100轮训练也尚未收敛。

**阅读价值：**可用于比较训练重参数化方案，尤其适合研究循环网络或对批统计噪声敏感的生成模型、强化学习模型；报告还提供初始化、梯度分析及组合归一化的实验依据。

**证据与限制：**学习率自稳定的严格分析限于无动量的普通梯度下降，不能直接推广到 Adam；数据依赖初始化不直接适用于循环模型。DQN 比较存在实现及评估设置差异，报告使用最大评估分数，计算开销结论也依赖当时实现。

[原文](https://arxiv.org/pdf/1602.07868)
