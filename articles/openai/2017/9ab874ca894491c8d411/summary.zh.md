---
article_id: 9ab874ca894491c8d411
source_content_hash: 0581225b0521bed4fc0548a13ec8feff20d53b90dbcd023effd286a8f3ee32ca
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: PPO strikes a balance between ease of implementation, sample complexity,
  and ease of tuning
validation: schema, Chinese text, exact source anchor, source version
---

# 近端策略优化（PPO）

文章介绍 PPO，通过控制新旧策略之间的变化，在实现难度、样本效率和调参成本之间取得平衡。相比此前采用自适应 KL 惩罚的版本，新目标函数支持随机梯度下降并省去该惩罚的自适应调整；官方报告其在连续控制测试中表现领先，在 Atari 上接近更复杂的 ACER。当时发布了 PPO 与 TRPO 的并行实现，后续更新还称 GPU 版本 PPO2 在 Atari 上约快三倍。

**阅读价值：**可用于理解策略更新幅度为何影响训练稳定性，以及选择强化学习基线时如何权衡复杂度、样本效率与运行速度。

**证据与限制：**性能与速度比较对应当时测试及实现；所给正文缺少目标函数本体，不能仅凭该文本还原算法，也不应将历史内部默认算法视为当前状态。

[原文](https://openai.com/index/openai-baselines-ppo)
