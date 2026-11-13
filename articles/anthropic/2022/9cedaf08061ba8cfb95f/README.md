# 重复数据学习的缩放规律与机制解释

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-21

研究在多数数据唯一、少量数据多次重复的设置下训练语言模型，发现明显双下降现象：特定重复频率会使训练中期测试损失上升。一个例子中，将0.1%的数据重复100次，可使8亿参数模型退化到4亿参数模型的表现；研究还观察到复制能力及归纳头等泛化相关结构受损，提出记忆占用模型容量可能解释这种退化。

### 用途

为评估数据去重和高质量样本重复加权策略提供参考，并将性能变化与模型内部机制联系起来。

### 证据与限制

容量被记忆占用是作者提出的机制假说，不能视为已确立的普遍因果解释；具体退化程度取决于实验中的重复频率与训练设置。

[原文](https://www.anthropic.com/research/scaling-laws-and-interpretability-of-learning-from-repeated-data)
