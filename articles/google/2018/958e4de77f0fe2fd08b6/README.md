# 安全优先的AI数据中心制冷自主控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-08-17

博客介绍DeepMind与Google将此前的AI制冷推荐系统升级为直接控制系统：云上AI每五分钟读取数千个传感器快照，用深度神经网络预测不同动作组合对能耗的影响，在安全约束下选出节能动作并经本地控制系统二次验证后执行。官方报告该系统在多个Google数据中心运行数月后平均节能约30%，性能在九个月内从12%提升至约30%。

### 用途

了解工业场景中AI直接控制系统的安全设计，包括不确定性估计、双层验证和随时退出AI控制模式等八种机制，可作类似控制的参考案例。

### 证据与限制

节能数据为Google当时的官方报告，系统优化边界被刻意收窄以保安全；结果限于数据中心制冷场景，博客未给出其他工业环境的验证。

[原文](https://deepmind.google/blog/safety-first-ai-for-autonomous-data-centre-cooling-and-industrial-control)
