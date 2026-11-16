# Agent57：全面超过Atari57人类基线

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-03-31

博客介绍，Agent57是首个在全部57款Atari 2600游戏中得分超过人类基线的深度强化学习智能体。它在Never Give Up的长期与短期新颖性奖励、分布式离策略学习之上加入元控制器，用滑窗UCB为各执行者选择探索程度和回报时间尺度。它不仅改善均值和中位数，还提升最难游戏的第5百分位表现。

### 用途

可用于研究探索与利用、回报时间尺度的自适应调度，也提醒评测不能只看均值，应检查最差百分位和逐游戏覆盖。

### 证据与限制

结论限于Atari57；官方称训练耗费大量计算和时间、数据效率可改进，平均表现仍可更高，且部分游戏远未最优，不能据此推断通用智能。

[原文](https://deepmind.google/blog/agent57-outperforming-the-human-atari-benchmark)
