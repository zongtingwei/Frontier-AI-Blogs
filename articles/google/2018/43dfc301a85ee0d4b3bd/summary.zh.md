---
article_id: 43dfc301a85ee0d4b3bd
source_content_hash: 24d7d836a676ec00e1d7bc978adbe2f2a8724031168f6e4813e804e10b008408
generated_at: '2026-11-16T15:45:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 24d7d836a676ec00e1d7
source_anchor: We propose Scheduled Auxiliary Control (SAC-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:57+00:00'
  source_content_hash: 24d7d836a676ec00e1d7bc978adbe2f2a8724031168f6e4813e804e10b008408
  reading_scope: full_text
---

# SAC-X：通过调度辅助任务解决稀疏奖励机器人操作问题

报告提出 Scheduled Auxiliary Control（SAC-X），一种面向稀疏奖励的强化学习方法。智能体同时通过 off-policy RL 学习一组基于自身感觉（本体感觉、触觉、图像中物体位置等）定义的辅助任务（intention），并由一个高层调度器在每个片段内（实验中每 180 步，共 360 步片段）选择执行哪个 intention，以主动探索并触发外部稀疏奖励；策略评估使用 Retrace，调度器采用基于最近 50 条轨迹蒙特卡洛回报估计的 Boltzmann 策略（SAC-Q），另有均匀随机调度版本 SAC-U。实验基于 Kinova Jaco 机械臂：在模拟中，SAC-U 和 SAC-Q 均可靠学会两个方块堆叠（约每 actor 5000 episodes），从原始像素输入也能学到同类行为，DDPG 基线完全失败，IUA 变体更慢且不稳定；'香蕉'堆叠实验显示学习型调度器优势更明显；含 4 个外部任务和 15 个辅助任务的清理任务中只有 SAC-Q 学会了最难的'把所有物体放入箱中'任务，SAC-U 只能放入单个方块。真实机器人上，采用 4 维笛卡尔速度加手指控制，SAC-Q 经约 1200 episodes、约 10 小时学会举起方块，约 50 次测试中成功率 100%，并成功学会 bring 任务。

**阅读价值：**为稀疏奖励 RL 提供了不依赖人工奖励塑形或示范的方案设计参考：用可计算的简单感觉辅助奖励加调度机制驱动探索，可直接借鉴其辅助奖励定义、网络架构（共享 200 单元层加 intention 门控）、Retrace 评估与分布式 off-policy 实现细节，用于机器人操作或其他长序列稀疏奖励任务的方法设计。

**证据与限制：**主要结果来自 MuJoCo 仿真中的 Kinova Jaco 机械臂任务，仿真实验使用 36 个 actor 和 36 个 learner 收集数据，牺牲了数据效率换取墙钟时间；真实机器人实验仅覆盖举和搬运两个任务，且改用了笛卡尔控制器并调整了辅助奖励（如加入距离塑形项），并非全部沿用仿真设置。对比基线为 DDPG、IUA、SAC-U，均为当时方法，结论限于报告所测任务条件。

[原文](https://arxiv.org/pdf/1802.10567)
