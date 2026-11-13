# 通过 L₀ 正则化学习稀疏神经网络

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-12-04

文章摘要提出在训练中让部分权重精确归零的 L₀ 正则化方法，以学习稀疏网络结构。针对 L₀ 范数不可微的问题，方法引入非负随机门控，并利用特定门控分布下期望 L₀ 范数对分布参数可微的性质进行优化。作者进一步构造 hard concrete 分布，使门控参数与网络参数可通过随机梯度下降联合学习，并为条件计算提供建模方式。

### 用途

为研究训练期间剪枝、可学习网络结构和条件计算提供技术入口，重点在于将离散稀疏选择转化为可优化的期望目标。

### 证据与限制

所给内容仅为摘要，虽提及实验验证，但没有数据集、稀疏率、加速比或泛化提升数值，不能据此确定实际部署收益。

[原文](https://openai.com/index/learning-sparse-neural-networks-through-l0-regularization)
