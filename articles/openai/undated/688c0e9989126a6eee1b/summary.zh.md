---
article_id: 688c0e9989126a6eee1b
source_content_hash: 323d00a89319bd57116b1d0220a0c919a7f2dfcaf42fde925a844abbaf019341
generated_at: '2026-11-13T15:10:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 323d00a89319bd57116b
source_anchor: our ES implementation only needs to communicate scalars
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:27+00:00'
  source_content_hash: 323d00a89319bd57116b1d0220a0c919a7f2dfcaf42fde925a844abbaf019341
---

# Evolution Strategies 作为强化学习的可扩展替代方案技术报告

报告探讨用 Evolution Strategies（ES）这一黑盒优化算法替代基于 MDP 的 Q-learning 和策略梯度方法。方法上，ES 对策略参数做各向同性高斯扰动，用得分函数估计器做随机梯度上升，仅依赖整段回合的标量回报，无需反向传播和价值函数近似；关键改进包括虚拟批归一化（Atari 上提升探索可靠性）、镜像采样（antithetic sampling）、对回报做秩变换的 fitness shaping，以及权重衰减。基于共享随机种子的通信策略使每个 worker 只需传输标量，实现高度并行：在 Amazon EC2 的 720 个 CPU 上每款 Atari 游戏约 1 小时训练，在 1,440 个 CPU 核上 10 分钟内解决 MuJoCo 3D Humanoid 行走任务，呈近线性加速。结果方面，ES 在多数 Atari 游戏上匹配 A3C 最终性能（使用 3 至 10 倍数据，但在 23 款游戏上更好、28 款上更差）；MuJoCo 上以不超过 10 倍样本代价匹配 TRPO 的最终策略性能，简单环境样本效率最高好 3 倍。报告还分析了 ES 在参数空间平滑相对策略梯度在动作空间平滑的方差优势，并展示对 frame-skip 参数的不变性。

**阅读价值：**可用于理解如何将黑盒优化大规模并行化以训练神经网策略，以及 ES 相对策略梯度在长回合、延迟奖励、无需价值函数场景下的适用条件；算法伪代码（Algorithm 1、2）与并行化实现细节可直接参考。

**证据与限制：**结果基于 MuJoCo 连续控制和 51 款 Atari 2600 游戏，Atari 结果为确定性策略评估、10 次重跑平均，仅与当时报告的 DQN/A3C 及 HyperNEAT 数据对比；ES 样本效率低于 A3C，缺少监督学习场景验证；报告指出随机有限差分式方法在最坏情况下步数随参数维度线性增长，实际效果取决于问题的内在维度。

[原文](https://arxiv.org/pdf/1703.03864)
