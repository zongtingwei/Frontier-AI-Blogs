# 会想象和规划的智能体：基于想象的规划架构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-07-20

博客介绍DeepMind两篇论文提出的基于想象的规划方法。智能体配备“想象编码器”神经网络，学习从内部模拟中提取对未来决策有用的信息并忽略无关内容，从而容忍不完美的环境模型、按任务调整想象轨迹数量、并学习不同的规划策略。在Sokoban推箱子和飞船导航两个任务上，想象增强智能体显著优于无想象基线，使用更少想象步数即可完成任务。

### 用途

说明了在模型不完美的环境中如何利用学习的内部模拟进行规划，其架构设计（编码器、manager组件、多模型权衡）可作为model-based RL研究的参考。

### 证据与限制

实验仅在Sokoban和飞船导航等模拟任务上进行，且每关只能尝试一次的设置是实验设计的一部分；博客承认可扩展的rich model-based智能体仍需进一步研究。

[原文](https://deepmind.google/blog/agents-that-imagine-and-plan)
