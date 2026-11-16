# PopArt：自适应缩放目标同时精确保留输出

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-09-13

博客介绍DeepMind提出的PopArt技术，用于解决多任务强化学习中奖励尺度差异导致智能体偏向高奖励任务的问题。PopArt通过估计并归一化目标（如分数）的均值与方差来稳定学习，并在更新统计量时反向调整网络，使已学得的输出不被破坏。将PopArt应用于IMPALA后，单个智能体在57款Atari游戏上达到超过人类中位数的成绩。

### 用途

了解多任务强化学习中奖励归一化的具体实现方式，以及其相对奖励裁剪的优势；文中给出的Ms. Pac-Man对比案例可帮助理解裁剪如何改变智能体目标。

### 证据与限制

结果基于DeepMind当时的实验报告与arXiv论文（1809.04474），限于57款Atari游戏和IMPALA架构；博客未提供真实世界多模态任务的验证。

[原文](https://deepmind.google/blog/preserving-outputs-precisely-while-adaptively-rescaling-targets)
