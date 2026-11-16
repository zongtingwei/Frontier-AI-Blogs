# DeepNash以博弈论和深度强化学习掌握Stratego

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-12-01

发表于Science的研究介绍DeepNash：它通过自我对弈，从零学习不完全信息棋类游戏Stratego，不显式建模对手私有状态，也不用蒙特卡洛树搜索，而以Regularised Nash Dynamics（R-NaD）逼近纳什均衡。官方报告称，它对最强Stratego机器人胜率超过97%，在Gravon对顶尖人类专家胜率为84%，进入历史前三，并学会随机化部署、信息侦察和诈唬。

### 用途

为不完全信息、长序列双人零和博弈提供可复现的方法案例；博客指出R-NaD代码已开源，便于研究均衡学习与策略随机化。

### 证据与限制

胜率限于所列机器人、Gravon对局和当时平台排名；Stratego表现不能证明现实决策有效。R-NaD可直接用于其他双人零和博弈，但交通等多参与者应用只是研究设想，尚无相应结果。

[原文](https://deepmind.google/blog/mastering-stratego-the-classic-game-of-imperfect-information)
