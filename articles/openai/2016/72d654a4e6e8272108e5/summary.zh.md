---
article_id: 72d654a4e6e8272108e5
source_content_hash: f17152e03bb3c1475bd0284434db639fefb86115088e7b0bad3da5fe94ec2335
generated_at: '2026-11-13T08:36:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 002ae0adcacf6e
source_anchor: we can force the global latent code to discard irrelevant information
  such as texture
validation: schema, Chinese text, exact source anchor, source version
---

# 变分有损自编码器

文章提出将变分自编码器（VAE）与神经自回归模型结合，通过架构设计控制全局潜变量保留的信息，使其学习图像整体结构并舍弃纹理等细节。该方法让自编码过程具有选择性的有损特征，同时用自回归模型构建先验与解码分布。作者报告，其在 MNIST、OMNIGLOT 和 Caltech-101 Silhouettes 的密度估计任务上取得了当时最优结果。

**阅读价值：**为研究如何控制潜在表示的信息内容、兼顾全局表征与生成建模提供方法参考。

**证据与限制：**所给文本仅为摘要，没有架构细节、具体指标或消融实验；密度估计结果不能直接证明下游分类性能提升。

[原文](https://openai.com/index/variational-lossy-autoencoder)
