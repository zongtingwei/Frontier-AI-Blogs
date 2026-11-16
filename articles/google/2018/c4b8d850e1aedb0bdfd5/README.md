# SAC-X：通过调度辅助任务让机器人从零学会操控

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-02-28

博客介绍DeepMind提出的Scheduled Auxiliary Control（SAC-X）方法：智能体先学习一组探索传感器空间的内部辅助任务（如激活触觉传感器、感知腕部力、最大化关节角度等），并通过调度模块基于meta-learning自主选择当前意图，利用基于回放的off-policy学习从偶然奖励中受益。实验显示该方法在模拟和真实机械臂上从零完成堆叠、收纳等任务，包括在真实机械臂上直接学会拾取与放置，无需仿真预训练。

### 用途

了解在稀疏奖励、最小先验知识下学习复杂控制任务的思路，以及辅助任务设计与调度机制如何提升数据效率，可用于机器人操控与RL研究参考。

### 证据与限制

结果限于论文所述的模拟与实验室机械臂任务（论文arXiv:1802.10567），任务范围有限；博客声称的通用性属于作者展望，属参考价值而非普适验证。

[原文](https://deepmind.google/blog/learning-by-playing)
