---
article_id: 056a847a80e17ec37be6
source_content_hash: 456e2605beac72bbb9baf9c5548504f68294d671195bc2ae5bfa98f2c4319760
generated_at: '2026-12-19T06:33:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 456e2605beac72bbb9ba
source_anchor: repeatedly sampling a task, performing stochastic gradient descent
  on it, and updating the initial parameters towards the final parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:36+00:00'
  source_content_hash: 456e2605beac72bbb9baf9c5548504f68294d671195bc2ae5bfa98f2c4319760
  reading_scope: full_text
---

# Reptile：一种可扩展的元学习算法

博客介绍 Reptile，一种简单的元学习算法：反复采样任务，对任务做随机梯度下降，并把初始参数向该任务学到的最终参数方向更新。与 MAML 不同，Reptile 不展开计算图、不算二阶导数，只需黑盒调用 SGD 或 Adam 等优化器，计算和内存开销更低。实验显示 Reptile 与 MAML 在 Omniglot 和 Mini-ImageNet 少样本分类基准上表现相近，且因更新方差更低而收敛更快。

**阅读价值：**可用于理解一阶元学习方法的原理与实现差异；官方在 GitHub 开源了 TensorFlow 实现（含 Omniglot 与 Mini-ImageNet 复现代码）和基于 PyTorch 的少样本正弦回归最小示例，可供复现实验或学习元学习编程参考。

**证据与限制：**性能对比限于博客所述的 Omniglot 和 Mini-ImageNet 少样本分类基准，不涵盖其他任务或更大规模数据；算法需 k>1 步更新才有效，k=1 退化为联合训练，在无法零样本学习的任务上几乎学不到内容。博客称相关分析对 SGD 泛化性的解释属于参考价值，文中关于 Reptile 与一阶 MAML 关系的表述经读者反馈后已修订。

[原文](https://openai.com/index/reptile)
