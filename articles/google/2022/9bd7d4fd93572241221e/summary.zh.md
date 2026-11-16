---
article_id: 9bd7d4fd93572241221e
source_content_hash: 5bc8fbac25fee7c275749f61eb18f98e18240177c8c4e49d7063644881073096
generated_at: '2026-11-16T11:12:05+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5bc8fbac25fee7c27574
source_anchor: First, we converted the problem of finding efficient algorithms for
  matrix multiplication into a single-player game.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:05+00:00'
  source_content_hash: 5bc8fbac25fee7c275749f61eb18f98e18240177c8c4e49d7063644881073096
  reading_scope: full_text
---

# AlphaTensor用强化学习发现矩阵乘法算法

博客介绍发表于Nature的AlphaTensor，将寻找高效矩阵乘法算法转化为对三维张量归零的单人游戏，并从零强化学习。它重新发现Strassen算法，在多种矩阵规模上超过已有方法，例如4×5与5×5矩阵相乘所需乘法由当时80次降至76次；面向Nvidia V100 GPU和Google TPU v2优化时，大矩阵乘法比同硬件常用算法快10%至20%。

**阅读价值：**展示如何把可证明正确的算法发现纳入强化学习，并为复杂度研究、特定硬件优化和其他基础计算任务的自动算法搜索提供参考。

**证据与限制：**速度结果限于所测矩阵、算法和两类硬件，76次示例也不代表所有规模；博客未给出通用渐近复杂度答案。能效、数值稳定性及其他计算任务的应用属于后续研究可能性，并非已验证收益。

[原文](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor)
