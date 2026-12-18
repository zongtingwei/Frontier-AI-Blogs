# Proximal Policy Optimization (PPO) 算法与 baselines 发布介绍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-07-20

博客介绍 OpenAI 发布的 Proximal Policy Optimization (PPO)，一类策略梯度强化学习算法。官方称其实现和调参比 ACER、TRPO 更简单，性能相当或更好，并给出一种用裁剪比率目标函数替代 KL 惩罚的新变体。博客介绍 PPO 当时已成为 OpenAI 默认强化学习算法，并同时发布基于 MPI 的 PPO 与 TRPO 并行实现、GPU 版 PPO2（在 Atari 上约快 3 倍）及 ACER 实现。

### 用途

帮助读者了解 PPO 的设计动机、与 TRPO/ACER 的取舍，以及当时 baselines 代码库（PPO、PPO2、ACER、TRPO）和 Roboschool 预训练策略的功能与适用场景。

### 证据与限制

性能比较为官方自报结果；PPO2 约 3 倍加速仅针对当时 Atari 基线实现。文中新目标函数变体据称在连续控制任务上表现最好、在 Atari 上接近 ACER，属于当时测试结论，不代表当前软件状态。

[原文](https://openai.com/index/openai-baselines-ppo)
