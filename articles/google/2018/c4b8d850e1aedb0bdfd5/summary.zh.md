---
article_id: c4b8d850e1aedb0bdfd5
source_content_hash: 162976a05d370338f2590d7aa479132b9d85ac5e16c248f7228c9c6e83cc1268
generated_at: '2026-11-16T11:05:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 162976a05d370338f259
source_anchor: an agent has to learn to explore and master a set of basic skills first
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:55+00:00'
  source_content_hash: 162976a05d370338f2590d7aa479132b9d85ac5e16c248f7228c9c6e83cc1268
  reading_scope: full_text
---

# SAC-X：通过调度辅助任务让机器人从零学会操控

博客介绍DeepMind提出的Scheduled Auxiliary Control（SAC-X）方法：智能体先学习一组探索传感器空间的内部辅助任务（如激活触觉传感器、感知腕部力、最大化关节角度等），并通过调度模块基于meta-learning自主选择当前意图，利用基于回放的off-policy学习从偶然奖励中受益。实验显示该方法在模拟和真实机械臂上从零完成堆叠、收纳等任务，包括在真实机械臂上直接学会拾取与放置，无需仿真预训练。

**阅读价值：**了解在稀疏奖励、最小先验知识下学习复杂控制任务的思路，以及辅助任务设计与调度机制如何提升数据效率，可用于机器人操控与RL研究参考。

**证据与限制：**结果限于论文所述的模拟与实验室机械臂任务（论文arXiv:1802.10567），任务范围有限；博客声称的通用性属于作者展望，属参考价值而非普适验证。

[原文](https://deepmind.google/blog/learning-by-playing)
