# 通过 Q 函数集成实现 UCB 探索

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-05

这篇摘要介绍利用多个 Q* 函数组成的集成改善深度强化学习探索的方法，将多臂老虎机中的已有算法迁移到 Q-learning 场景。研究提出基于置信上界（UCB）的探索策略，并报告在 Atari 基准上取得显著提升。

### 用途

为研究价值函数集成与探索策略的结合提供简明入口，可作为探索算法选型的参考。

### 证据与限制

页面仅提供摘要，没有说明集成构造、比较基线、具体增益或实验设置，无法据此判断复现成本和适用边界。

[原文](https://openai.com/index/ucb-exploration-via-q-ensembles)
