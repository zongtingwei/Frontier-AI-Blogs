# 迈向单义性：用字典学习分解语言模型

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-05

这则研究摘要介绍以神经元激活的线性组合构成“特征”，作为比单个神经元更易理解的模型分析单位。作者在一个 Transformer 语言模型中，将含512个神经元的一层分解为4000多个特征，分别对应 DNA 序列、法律语言、HTTP 请求等模式，其中许多性质难以通过孤立观察神经元激活发现。

### 用途

为阅读相关字典学习研究提供概念入口，帮助理解分布式激活模式与单个神经元分析之间的区别。

### 证据与限制

所给页面仅含简短摘要，未说明具体训练配置、评价过程或干预结果，不能补入关联论文中未提供的实验内容，也不能外推至大型模型。

[原文](https://www.anthropic.com/research/towards-monosemanticity-decomposing-language-models-with-dictionary-learning)
