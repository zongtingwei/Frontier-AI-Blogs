---
article_id: 582ffe6ecec5b46451f5
source_content_hash: a3c5aab8378ea4000475fc34ff38491f8afcb8835551acf67e35aeafb95ab6f7
generated_at: '2026-11-16T15:49:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a3c5aab8378ea4000475
source_anchor: The first options added hurt exploration, but when enough
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:34+00:00'
  source_content_hash: a3c5aab8378ea4000475fc34ff38491f8afcb8835551acf67e35aeafb95ab6f7
  reading_scope: full_text
---

# 基于拉普拉斯框架的强化学习选项发现报告

报告提出用图拉普拉斯特征分解（PVF，proto-value functions）来发现强化学习中的选项。核心概念是eigenpurpose：以学习表示的主方向定义内在奖励函数 r(s,s') = e'(φ(s')−φ(s))，对应的最优策略称为eigenbehavior，从而得到eigenoptions；这些选项与任务无关、覆盖全状态空间且在不同时间尺度上运行。报告证明每个eigenoption必有终止状态（Theorem 3.1），并提出基于incidence矩阵采样的算法，在tabular情形下与拉普拉斯方法等价（Theorem 5.1），可扩展到线性函数逼近。实验在10×10网格、I-Maze、4-room域和Atari 2600游戏（ALE，RAM状态1,024位，25,000行采样转移的SVD）上进行：以扩散时间（diffusion time）度量，加入足够多eigenoptions后探索明显优于纯原始动作随机游走，但只加少量选项反而损害探索；仅用bottleneck（门）选项也提高扩散时间。奖励累积实验中用Q-Learning（α=0.1，γ=0.9），64个选项结果最好，且性能对选项数量较稳健。Atari中Freeway的option #445在不使用外部奖励情况下得28分，接近当时最先进算法。

**阅读价值：**适合想了解任务无关技能发现和分层强化学习选项构造的研究者：报告给出eigenpurpose的明确定义、终止性证明、采样式算法（含与拉普拉斯特征向量的等价定理），并提供了两个可用于评估选项探索价值的思路——diffusion time指标，以及“少量选项反而妨碍探索、且bottleneck选项不适合探索”的实证结论，可用于设计探索策略或对比实验。

**证据与限制：**主要实验限于确定性转移的小型网格域和I-Maze；函数逼近部分在Atari上仅为报告自述的“anecdotal evidence”（轶事性证据），选项评估依赖模拟器前瞻的贪心近似，且 FREeway 分数是当时结果、未与其他方法系统性对比；使用64选项效果最好但选项数量是一个额外的模型选择参数。

[原文](https://proceedings.mlr.press/v70/machado17a/machado17a.pdf)
