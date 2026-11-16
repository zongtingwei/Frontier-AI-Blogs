# 数据、架构还是损失函数：多模态Transformer成功的关键因素分析

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-02-02

博客介绍一项对多模态Transformer预训练的系统分析，考察注意力机制、损失函数和预训练数据三方面的贡献。研究发现多模态注意力（语言与图像transformer相互关注）是关键，甚至比更大更深的模型更重要；同时掩码区域建模损失并非必需，且数据集的噪声水平和语言与评测任务的相似性比数据规模更能预测性能。

### 用途

帮助研究者在设计多模态模型时判断应投入资源于架构（多模态注意力）还是数据清洗，并意识到现有图像损失可能未充分利用图像模态的信号。

### 证据与限制

结论基于博客发表时的模型（如UNITER、CLIP）和数据集分析，属于相关性观察而非因果证明；数据集噪声与性能的关系需针对具体任务验证。

[原文](https://deepmind.google/blog/data-architecture-or-losses-what-contributes-most-to-multimodal-transformer-success)
