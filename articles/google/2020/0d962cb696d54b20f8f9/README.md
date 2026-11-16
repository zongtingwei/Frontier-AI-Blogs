# 通过行为组合实现快速强化学习：GPE 与 GPI 框架

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-10-12

博客介绍发表于 PNAS 的通用策略评估（GPE）与通用策略改进（GPI）框架：基于 successor features，智能体为每条策略记录多个特征统计量（如咖啡质量、距离），可在任意偏好组合下立即评估已知策略，并通过“拼接”多个策略构造出通常优于任何单一已知策略的新策略。在 10×10 网格拾取物体实验中，仅学习“找咖啡”和“找食物”两个策略的 GPE-GPI 智能体，无需额外训练即可完成“找咖啡并避开食物”等新任务，所需训练数据远少于 model-free 的 Q-learning。

### 用途

为强化学习研究者提供在 model-free 与 model-based 之间折中的迁移学习思路，可用于快速适应新偏好/新奖励设定的任务，并了解 successor features 与行为组合的研究脉络。

### 证据与限制

主要实验为简单网格环境和此前论文中的三维环境与四足机器人导航；GPI 结果依赖已知策略的覆盖范围，不保证总是最优；博客称人类决策遵循类似原则的神经科学证据为初步性。

[原文](https://deepmind.google/blog/fast-reinforcement-learning-through-the-composition-of-behaviours)
