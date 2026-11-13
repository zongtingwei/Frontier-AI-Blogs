# 将语言模型分解为可理解的组成部分

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-05

文章介绍用字典学习把神经元激活分解为更易解释的特征：研究在小型 Transformer 中，将含512个神经元的一层拆分为4000多个特征，分别对应 DNA 序列、法律语言等模式。盲评和自动解释测试显示这些特征比单个神经元更易理解，人工激活特征也能产生可预测的行为变化，为从模型内部分析和干预行为提供初步证据。

### 用途

适合建立机制可解释性的基本认识，理解为何神经元的线性组合可能比孤立神经元更适合作为分析单位，以及如何用干预检验解释。

### 证据与限制

实验成功限于小模型，扩展到更大、更复杂的前沿模型仍是后续挑战。特征可解释性和定向干预结果不等于已经完整理解模型，也不能直接证明模型安全。

[原文](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)
