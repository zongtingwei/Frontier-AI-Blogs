# 特征叠加的玩具模型

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-09-14

研究使用在稀疏特征合成数据上训练的小型 ReLU 网络，考察模型如何以及何时表示超过自身维度数量的特征，并将这一现象称为叠加。摘要指出，特征稀疏时，叠加能够实现超出线性模型的压缩，但会引入需要非线性过滤处理的特征干扰。

### 用途

为理解神经网络如何在有限维度中容纳更多特征，以及压缩与干扰之间的关系提供概念参考。

### 证据与限制

所给文本仅为简短摘要，研究对象是合成数据上的小型网络，未提供大型实际模型的验证结果。

[原文](https://www.anthropic.com/research/toy-models-of-superposition)
