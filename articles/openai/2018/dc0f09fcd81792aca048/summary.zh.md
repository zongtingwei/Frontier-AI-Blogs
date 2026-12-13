---
article_id: dc0f09fcd81792aca048
source_content_hash: ccc01847b73bcbe78129ea9067d97e0edb9b8b817e3cd4df83931f5064095587
generated_at: '2026-12-13T13:05:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ccc01847b73bcbe78129
source_anchor: An alternative is to add noise directly to the agent's parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:21+00:00'
  source_content_hash: ccc01847b73bcbe78129ea9067d97e0edb9b8b817e3cd4df83931f5064095587
  reading_scope: full_text
---

# 参数空间噪声探索：ICLR 2018 技术报告

该报告提出在强化学习中用参数空间噪声替代传统动作空间噪声进行探索：在每个回合开始时对策略网络参数 θ 加高斯扰动（θ̃ = θ + N(0, σ²I)），扰动策略在整个 rollout 中保持固定，使相同状态产生一致动作，形成状态相关的结构化探索。为使深度网络扰动有效，报告在扰动层间加入 layer normalization，并提出自适应噪声缩放：根据扰动前后策略在动作空间的距离（DQN 用 KL 散度，DDPG 用动作空间均方距离，TRPO 用信任域约束）调整 σ。实验在 ALE 的 21 个 Atari 游戏（DQN，4000万帧）和 OpenAI Gym 连续控制任务（DDPG、TRPO）上进行，结果显示参数噪声常优于 ε-greedy 与高斯动作噪声，尤其在一致性要求高的游戏（Enduro、Freeway）和稀疏奖励环境（SparseCartpoleSwingup、SparseMountainCar 中仅参数噪声学会成功策略）；与演化策略（ES）对比，DQN+参数噪声仅用 4000 万帧即在 21 个游戏中 15 个超过训练 10 亿帧的 ES。

**阅读价值：**为深度 RL 提供一种实现简单的探索替代方案，可直接与 DQN、DDPG、TRPO 等现成算法结合；报告给出各算法的距离度量、自适应缩放公式和完整超参数，参考实现已开源，可用于在稀疏奖励或需要一致性行为的任务中改进探索。

**证据与限制：**参数噪声不保证更优探索：在极难探索的游戏（如 Montezuma's Revenge）中参数噪声 DQN 得分为 0；DQN 参数噪声得分 15/21 优于 ES，但在 Gravitar、Solaris、WizardOfWor 等游戏上更差；报告也指出当最优动作需随状态变化时参数噪声可能效果较差，需逐任务评估。结果均基于 ALE、Gym/rllab 模拟环境，未涉及真实机器人或临床场景。

[原文](https://arxiv.org/pdf/1706.01905)
