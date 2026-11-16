# QwQ-32B：强化学习驱动的推理模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-06

博客介绍 32B 参数的 QwQ-32B 推理模型，称其性能可比拥有 671B 参数（激活 37B）的 DeepSeek-R1。训练从冷启动检查点出发，第一阶段用结果奖励（数学准确校验器与代码执行服务器）做数学与编码任务的强化学习，第二阶段用通用奖励模型和规则校验器做通用能力 RL，提升指令遵循与 Agent 表现。模型在数学、编码和通用问题求解基准上与 DeepSeek-R1-Distill 系列、o1-mini 等对比。

### 用途

可了解其两阶段 RL 训练方案（结果奖励代替传统奖励模型）及如何在强化学习中结合 Agent 能力与环境反馈；提供 Transformers 与 DashScope 的调用示例，模型以 Apache 2.0 开源。

### 证据与限制

与 DeepSeek-R1 的可比性为官方基准图示自报，文章未列出具体分数；RL 细节相对简略，训练数据与超参未在博客中完整披露。

[原文](https://qwenlm.github.io/blog/qwq-32b)
