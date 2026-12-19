# Safety Gym：面向约束强化学习与安全探索的环境套件

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-11-21

博客介绍 OpenAI 发布的 Safety Gym，一套用于衡量强化学习智能体在训练时遵守安全约束进展的环境与工具。套件包含三种机器人（Point、Car、Doggo）、三类任务（Goal、Button、Push），每个任务设两档难度，机器人在杂乱环境中导航并完成任务，发生碰撞等不安全行为会产生独立于任务奖励的 cost。官方还发布 Safety Starter Agents 代码库，并对 PPO、TRPO、其拉格朗日惩罚版本及 CPO 进行了基准评测。

### 用途

可用于研究和比较约束强化学习算法在安全探索问题上的表现；官方提供的基准评测结果与学习曲线示例（用平均回合回报、cost 总和等指标）可作为搭建实验的起点，配套代码便于复现和后续研究。

### 证据与限制

博客的评测属于作者初步结果，仅覆盖所列几种算法与该套件内的仿真环境，不代表真实世界安全表现；Lagrangian 方法优于 CPO 的结论是对此前一项领域结果的推翻，仍需更多验证；当时最难环境对现有技术可能过于困难。

[原文](https://openai.com/index/safety-gym)
