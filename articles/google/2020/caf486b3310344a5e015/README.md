# Acme：DeepMind发布的分布式强化学习框架

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-06-01

博客介绍DeepMind开源的强化学习框架Acme，目标包括提升方法与结果的可复现性、简化新算法设计、提高智能体代码可读性。其设计将智能体拆分为“行动”与“从数据学习”两部分，可在小规模与大规模实验间无缝切换；配套发布Reverb数据存储系统（用于经验回放，支持FIFO和优先队列）以及D4PG、MPO、DQN、R2D2等智能体的单进程实现，并在control suite、Atari和bsuite上做了基准测试。

### 用途

适合研究者和学生用同一套代码先小规模实验再扩展为分布式训练；4个并行actor即可在小型控制任务上把学得最优策略的时间缩短到一半以下。

### 证据与限制

首版发布以单进程智能体为主；博客中的并行加速数据针对特定环境与任务（如D4PG在连续控制和Atari），不保证对所有任务同等适用。

[原文](https://deepmind.google/blog/acme-a-new-framework-for-distributed-reinforcement-learning)
