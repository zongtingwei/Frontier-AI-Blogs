# AlphaGo结合树搜索与深度网络攻克围棋

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-01-27

AlphaGo将高级树搜索与12层策略网络、价值网络结合，先用3000万个人类专家着法训练，使人类走法预测率达57%，此前纪录为44%，再通过自我对弈和强化学习发现策略。官方报告它在与其他程序的500局中仅负1局，并于前一年10月以5比0击败欧洲冠军樊麾，成为首个击败职业围棋选手的程序；当时计划3月挑战李世石。

### 用途

文章清楚区分模仿人类着法与自我对弈强化学习，可作为理解策略网络、价值网络和树搜索如何协同解决超大搜索空间问题的历史案例。

### 证据与限制

结果只证明当时围棋对弈表现，并依赖大量计算和Google Cloud Platform；气候建模、疾病分析等现实用途仅为未来设想，不能由棋类胜利推断已实现。

[原文](https://blog.google/innovation-and-ai/products/alphago-machine-learning-game-go)
