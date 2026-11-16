# IMPALA：用于分布式训练的可扩展智能体架构与V-trace

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-02-05

博客介绍DeepMind发布的DMLab-30任务集——基于开源环境DeepMind Lab构建、视觉与动作空间统一但目标多样的30个任务——以及面向多任务训练的Importance Weighted Actor-Learner Architecture（IMPALA）。该架构将行动者与学习者完全解耦：行动者仅收集经验，由一个或多个学习者计算梯度，配合新提出的off-policy校正算法V-trace弥补策略滞后。官方报告称其数据处理量比同类智能体高一到两个数量级，在DMLab-30上数据效率是分布式A3C的10倍、最终分数为其两倍，且吞吐量随行动者和学习者数量近乎线性扩展。

### 用途

了解大规模分布式强化学习的架构设计（解耦actor-learner、off-policy校正）及其吞吐与数据效率数据，DMLab-30可作为多任务RL研究的评测环境。

### 证据与限制

效率与分数提升数据来自DeepMind官方报告，限于DMLab-30等所述环境下的对比；软件发布状态为当时情况，不保证当前可用。

[原文](https://deepmind.google/blog/scalable-agent-architecture-for-distributed-training)
