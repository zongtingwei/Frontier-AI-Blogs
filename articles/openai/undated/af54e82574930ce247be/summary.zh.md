---
article_id: af54e82574930ce247be
source_content_hash: 83ea1cd6035fc2dd5154214b4049eb440df8a82d7cf1413a8c8de522d452f1d1
generated_at: '2026-11-13T15:47:47+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 83ea1cd6035fc2dd5154
source_anchor: Our experiments show that the exploration strategy achieves improved
  learning performance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:46+00:00'
  source_content_hash: 83ea1cd6035fc2dd5154214b4049eb440df8a82d7cf1413a8c8de522d452f1d1
---

# 利用 Q 函数集成实现上置信界探索

报告提出基于 Q 函数集成的深度强化学习探索方法：以独立初始化、共享卷积层的多头网络近似最优 Q 函数的后验，通过经验回放和 Double DQN 目标网络训练，并在集成多数投票基线之外，以各动作 Q 值的均值加上标准差乘权重构造 UCB，鼓励选择价值较高或估计不确定的动作。实验使用10个网络头、探索权重0.1，在49款 Atari 游戏中每款训练4000万帧、运行两次；按连续100回合平均奖励的最大值比较，报告称 UCB 在30款游戏中取得四种方法中的最高成绩，集成投票也在多数游戏中优于 Double DQN 和 Bootstrapped DQN。与训练2亿帧的已发表 A3C+ 结果比较，UCB 在28款游戏中领先，但训练条件并不一致；附加的 InfoGain 奖励利用各网络动作分布之间的分歧促进探索，其收益依赖游戏和温度参数，没有带来一致提升。

**阅读价值：**可作为研究离散动作强化学习探索策略的参考：比较多数投票与均值加不确定性奖励，区分集成本身和探索规则的贡献，并利用附录超参数及逐游戏结果设计复现实验。

**证据与限制：**证据限于 Atari 基准，每款游戏仅两次试验，主表采用训练期间的最佳滑动窗口成绩。Q 后验与 UCB 均经过近似，报告未证明深度网络中的置信界具有理论覆盖保证；跨方法训练预算不同，不能据此推断普遍优势或真实环境表现。

[原文](https://arxiv.org/pdf/1706.01502)
