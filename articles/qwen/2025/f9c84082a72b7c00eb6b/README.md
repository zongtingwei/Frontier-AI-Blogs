# GSPO：面向语言模型可扩展强化学习的序列级优化算法

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-27

博客提出 Group Sequence Policy Optimization（GSPO），基于序列似然定义重要性比率并做序列级裁剪与优化。在从 Qwen3-30B-A3B-Base 微调的冷启动模型实验中，GSPO 相比 GRPO 在 AIME'24、LiveCodeBench、CodeForces 上以相同成本取得更高训练效率，并可随训练算力扩展持续提升。GSPO 还消除了 MoE 模型 RL 训练对 Routing Replay 策略的依赖，对精度差异更容忍。

### 用途

为 RL 训练中 GRPO 的不稳定与 MoE 专家激活波动问题提供序列级优化方案，可用于改进 RL 训练稳定性、简化基础设施（如直接使用推理引擎返回的似然值）。

### 证据与限制

实验基于单一 30B 量级 MoE 冷启动模型的自报结果；算法对其他规模与模型类型的适用性需自行验证，论文为 arXiv:2507.18071。

[原文](https://qwenlm.github.io/blog/gspo)
