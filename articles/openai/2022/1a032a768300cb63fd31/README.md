# 奖励模型过度优化的缩放规律

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-10-19

研究使用固定的“金标准”奖励模型代替人类提供标签，训练代理奖励模型，考察强化学习与 best-of-n 采样持续优化代理分数时，金标准分数如何变化。结果发现，两种优化方法对应不同函数形式，其系数随奖励模型参数量平滑变化；研究还分析数据规模、策略参数量及 KL 惩罚的影响，以量化代理目标过度优化问题。

### 用途

为比较奖励优化方法、研究优化强度与代理失真之间的关系提供实验参考。

### 证据与限制

实验以模型分数模拟真实偏好，不能直接等同于人类评价或实际对齐程度；所给摘要未提供具体函数、系数及完整实验范围。

[原文](https://openai.com/index/scaling-laws-for-reward-model-overoptimization)
