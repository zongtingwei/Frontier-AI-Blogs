# 一阶元学习算法研究

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-03-08

摘要研究如何仅用一阶导数学习易于微调的参数初始化，使模型能快速适应同一任务分布中未见过的任务。所分析的算法族包含一阶 MAML，并提出 Reptile：反复采样任务、训练模型，再将初始化移向该任务训练后的权重。作者报告少样本分类基准上的表现，并提供解释算法作用机制的理论分析。

### 用途

适合了解避免二阶导数的元学习方案，以及把任务内训练结果用于改进共享初始化的基本思路。

### 证据与限制

摘要未给出具体基准分数、计算开销或理论条件；任务来自既定分布，不能据此断言能快速适应任意分布外任务。

[原文](https://openai.com/index/on-first-order-meta-learning-algorithms)
