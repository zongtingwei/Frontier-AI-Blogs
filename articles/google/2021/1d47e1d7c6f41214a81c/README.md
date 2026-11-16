# EigenGame：把 PCA 重新表述为多智能体博弈

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-05-06

博客介绍 DeepMind 在 ICLR 2021 获杰出论文奖的 EigenGame，将主成分分析（PCA）从单智能体优化问题改写为多智能体博弈：每个玩家控制一个特征向量，通过最大化方差并对齐惩罚形成效用函数，其纳什均衡即 PCA 解。玩家可独立并行更新，算法可分布到数十个 Google Cloud TPU 上，对百 TB 级、百万特征规模的数据集在数小时内求出主成分，且更新规则与 Hebbian 学习存在联系。

### 用途

为大规模 PCA/SVD 计算提供可并行的新算法思路，也可作为设计多智能体效用与更新规则的机制设计案例。

### 证据与限制

扩展性结论基于当时特定硬件（TPU）上的实验；博客未给出与传统 PCA 算法的完整对比数据，细节需查阅原论文与后续工作 EigenGame Unloaded。

[原文](https://deepmind.google/blog/game-theory-as-an-engine-for-large-scale-data-analysis)
