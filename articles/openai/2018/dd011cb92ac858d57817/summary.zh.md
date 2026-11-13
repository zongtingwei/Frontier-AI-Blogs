---
article_id: dd011cb92ac858d57817
source_content_hash: 00b7252c6ea975cdfb72c5440d7878a678b6b06c73779eacbb7b5245a68a084b
generated_at: '2026-11-13T15:44:31+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 00b7252c6ea975cdfb72
source_anchor: we show that soft Q-learning is equivalent to a policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:31+00:00'
  source_content_hash: 00b7252c6ea975cdfb72c5440d7878a678b6b06c73779eacbb7b5245a68a084b
---

# 策略梯度与软Q学习在熵正则化条件下的等价关系

报告在带参考策略KL惩罚的强化学习框架中，从多臂老虎机推广到马尔可夫决策过程，将Q函数分解为状态价值与策略相对参考策略的对数概率项，证明在匹配的采样和目标设置下，n步软Q学习的期望损失梯度等于经温度系数缩放的策略梯度加价值拟合梯度；同时指出，正确的熵正则化回报需要计入未来熵项，并在价值函数保持不变等条件下建立阻尼Q回归与自然策略梯度的联系。Atari实验中，使用相同超参数训练3.2亿帧、汇总三个随机种子的A2C比较显示，将熵纳入回报的表现相当或可能略好；另一组实验保留A2C的数据收集与更新方式，调整策略和价值分支的梯度权重后，在线Q学习与策略梯度在多数游戏中的学习曲线几乎一致，且未使用目标网络或ε探索调度。报告也发现，温度为0.01时，未经调整的等价关系对应价值损失权重100，明显高于常用的0.5，并使两种方法学习不稳定，因此理论等价并不意味着直接替换更新公式就能获得相同的实际表现。

**阅读价值：**可作为统一理解价值方法与actor-critic方法的理论参考，帮助检查熵项是否完整进入回报、价值损失权重是否与温度匹配，并设计控制采样流程和网络结构的算法对照实验。

**证据与限制：**等价关系针对特定条件下的期望梯度，有限样本梯度及方差仍可不同，不能推广为所有Q学习与策略梯度算法完全等价。Atari实验规模有限；DQN比较每个游戏仅两次运行，熵奖励版的改善可能来自常数奖励鼓励更长回合，而非软更新本身。

[原文](https://arxiv.org/pdf/1704.06440)
