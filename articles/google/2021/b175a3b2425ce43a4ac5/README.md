# XLand 开放式训练催生通用能力智能体

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-27

博客介绍 DeepMind 论文《Open-Ended Learning Leads to Generally Capable Agents》与 3D 多人游戏环境 XLand。智能体使用带注意力机制的神经网络（GOAT），训练任务由动态任务生成配合种群训练（PBT）自动调整，多代训练相互接力。最终一代智能体在 4000 个世界、约 70 万种游戏中经历了 2000 亿训练步，在包括捉迷藏、夺旗等未见过的人类设计任务上表现出零样本泛化，并出现实验、工具使用等通用启发式行为。

### 用途

展示了开放式任务生成与多代训练结合的训练框架及按百分位评估泛化能力的方法，可供研究通用强化学习智能体参考。

### 证据与限制

结果限于 XLand 任务空间内的评测；泛化与协作行为多为观察性发现，博客指出难以判断其意图性，30 分钟微调优势仅见于论文中的特定任务。

[原文](https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play)
