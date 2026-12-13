---
article_id: ae7a9ffd8a6b5a80ba72
source_content_hash: a6dcaeddf7fc032508419c10807c8c077936ded899602309a06be64a37271832
generated_at: '2026-12-13T13:05:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a6dcaeddf7fc03250841
source_anchor: we point out that a competitive multi-agent environment trained with
  self-play can produce behaviors that are far more complex than the environment itself
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:45+00:00'
  source_content_hash: a6dcaeddf7fc032508419c10807c8c077936ded899602309a06be64a37271832
  reading_scope: full_text
---

# 通过多智能体竞争涌现复杂行为：ICLR 2018 会议论文

报告（发表于 ICLR 2018）提出四个 MuJoCo 3D 物理仿真竞争环境：Run to Goal、You Shall Not Pass、Sumo 和 Kick and Defend，使用 ant（12 自由度、8 驱动关节）和 humanoid（23 自由度、17 驱动关节）两种智能体进行 1v1 对抗。训练采用分布式 PPO（Adam 学习率 0.001，γ=0.995，λ=0.95，每次迭代采样 409600 个样本），Run to Goal 和 You Shall Not Pass 用 MLP 策略，Sumo 和 Kick and Defend 用 LSTM 策略。为解决稀疏竞争奖励下的探索问题，前期加入由简单运动奖励构成的探索奖励（约占 10-15% 训练轮次），随后线性退火至零，只保留稀疏竞争奖励。消融实验显示使用该课程的智能体明显胜过持续使用稠密奖励训练的智能体；对手采样实验中 Ant 在均匀随机采样全部历史版本（δ=0.0）时胜率最高，Humanoid 在 δ=0.5 时最优，而只对最新对手训练效果最差。智能体涌现出奔跑、阻挡、下蹲、冲撞、假动作踢球、手脚并用防守等复杂技能，且这些行为没有对应的稠密奖励项。集成训练多个策略可减少对特定对手的过拟合，对 humanoid 提升显著，对 ant 提升有限。环境随机化同样采用由小到大的课程式引入。Sumo 训练的智能体迁移到无对手的抗风站立任务时，在各力度等级下坚持步数均多于单智能体步态训练的智能体（如 600 力度下 123±57 对 95±20 步）。

**阅读价值：**为多智能体自博弈强化学习提供可复现的训练方案细节：探索奖励退火公式与退火轮次、对手历史采样阈值实验、环境随机化课程和策略池集成方法，可用于设计稀疏奖励下的 1v1 对抗训练；四个环境和训练好的策略参数开源在 GitHub（openai/multiagent-competition），可直接复现行为视频与对照实验。

**证据与限制：**结论限于 1v1、两两种智能体形态和这四个特定任务，实验基于模拟物理环境，未涉及真实机器人；涌现行为主要通过视频定性展示，缺乏系统量化指标；探索奖励权重沿用已有工作未调优；集成训练的收益因智能体形态而异，Sumo 抗风迁移实验样本为 200 回合且仅在特定施力模式下测试。

[原文](https://arxiv.org/pdf/1710.03748)
