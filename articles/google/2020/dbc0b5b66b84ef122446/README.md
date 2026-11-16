# 用图神经网络提升 Google Maps 到达时间预测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-09-03

博客介绍，DeepMind 与 Google Maps 将道路划分为由相邻路段组成的 Supersegments，以路段为节点、连续或相交关系为边，用单一图神经网络处理不同规模的道路子图并进行时空推理。官方报告柏林、雅加达等地实时 ETA 准确率最高提升50%，台中部分误差降低超过50%；生产化还采用 MetaGradients 动态调整学习率，并用多损失目标改善泛化。

### 用途

为交通预测提供可扩展的图建模方案，并说明变长图训练不稳定、消息传递、多目标损失及生产部署等工程问题与应对方法。

### 证据与限制

提升数据来自合作方自报，博客未给出完整数据集、对照实验或逐城市结果；用 MetaGradient 在训练中改变多损失组成仍属早期探索，不能视为已部署成效。

[原文](https://deepmind.google/blog/traffic-prediction-with-advanced-graph-neural-networks)
