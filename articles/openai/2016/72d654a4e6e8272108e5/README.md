# 变分有损自编码器

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-11-08

文章提出将变分自编码器（VAE）与神经自回归模型结合，通过架构设计控制全局潜变量保留的信息，使其学习图像整体结构并舍弃纹理等细节。该方法让自编码过程具有选择性的有损特征，同时用自回归模型构建先验与解码分布。作者报告，其在 MNIST、OMNIGLOT 和 Caltech-101 Silhouettes 的密度估计任务上取得了当时最优结果。

### 用途

为研究如何控制潜在表示的信息内容、兼顾全局表征与生成建模提供方法参考。

### 证据与限制

所给文本仅为摘要，没有架构细节、具体指标或消融实验；密度估计结果不能直接证明下游分类性能提升。

[原文](https://openai.com/index/variational-lossy-autoencoder)
