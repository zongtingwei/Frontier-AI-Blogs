# 多智能体强化学习中的自发以物易物行为（Fruit Market 环境）

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-16

DeepMind 博客介绍其论文构建的多智能体环境 Fruit Market：智能体在物理环境中生产、消费苹果和香蕉并相互交易，每种水果的生产专长与偏好错开，使交易对双方都有利。实验显示深度强化学习智能体学会了交易，其行为对供需变化的反应符合微观经济学理论预测；在水果分区域生长的场景中，出现了反映当地资源丰度的价格区域，部分智能体学会跨区域运货套利。该环境计划随 Melting Pot 环境套件的下一版本发布。

### 用途

为多智能体强化学习研究提供贸易、议价、专业化等经济行为的模拟环境，可用于研究智能体如何从经验学习经济决策，也可作为基于智能体的计算经济学研究工具；复现可使用 Melting Pot 中的环境。

### 证据与限制

结论来自仿真环境，环境规则（两类水果、错开的专长与偏好）较简化，与真实经济行为有距离；观察到的“理性决策”是模型行为与理论曲线的吻合，属参考价值，不能直接推断真实市场机制。

[原文](https://deepmind.google/blog/emergent-bartering-behaviour-in-multi-agent-reinforcement-learning)
