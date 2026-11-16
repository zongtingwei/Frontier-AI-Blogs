# AlphaTensor用强化学习发现矩阵乘法算法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-10-05

博客介绍发表于Nature的AlphaTensor，将寻找高效矩阵乘法算法转化为对三维张量归零的单人游戏，并从零强化学习。它重新发现Strassen算法，在多种矩阵规模上超过已有方法，例如4×5与5×5矩阵相乘所需乘法由当时80次降至76次；面向Nvidia V100 GPU和Google TPU v2优化时，大矩阵乘法比同硬件常用算法快10%至20%。

### 用途

展示如何把可证明正确的算法发现纳入强化学习，并为复杂度研究、特定硬件优化和其他基础计算任务的自动算法搜索提供参考。

### 证据与限制

速度结果限于所测矩阵、算法和两类硬件，76次示例也不代表所有规模；博客未给出通用渐近复杂度答案。能效、数值稳定性及其他计算任务的应用属于后续研究可能性，并非已验证收益。

[原文](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor)
