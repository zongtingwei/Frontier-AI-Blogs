# EdgeBench：测量真实环境学习的超长时程基准与扩展规律

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-07

博客介绍 ByteDance Seed 发布的 EdgeBench，一个面向真实环境学习的超长时程基准，包含134个任务、覆盖六个能力领域，每个任务支持至少12小时连续交互。基于约38,000小时交互，官方报告智能体环境学习性能总体符合 log-sigmoid 曲线（平均 R² = 0.998），且各代前沿模型的学习速度约每三个月翻倍。当时已开源51个任务及完整评测框架。

### 用途

可用于了解如何评测智能体从环境反馈中持续学习的能力，以及环境学习速度随模型代际演进的趋势；开源任务与评测框架可供复现和开展相关研究。

### 证据与限制

学习速度结论基于2025年9月至2026年5月间发布的模型、在18个初始表现相近任务上的2小时评测，属于厂商自报的拟合结果；log-sigmoid 拟合反映的是聚合平均轨迹，单任务曲线差异较大，结论不能直接推广到所有任务或模型。

[原文](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
