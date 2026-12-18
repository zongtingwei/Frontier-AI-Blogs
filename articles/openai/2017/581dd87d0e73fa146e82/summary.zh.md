---
article_id: 581dd87d0e73fa146e82
source_content_hash: 2b2deed8cfd87086f19fcaa1ef86879f9878294be6d1f3ef32ca1313f60b470b
generated_at: '2026-12-18T01:57:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2b2deed8cfd87086f19f
source_anchor: self-play allows simulated AIs to discover physical skills like tackling,
  ducking, faking, kicking, catching, and diving
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:26+00:00'
  source_content_hash: 2b2deed8cfd87086f19fcaa1ef86879f9878294be6d1f3ef32ca1313f60b470b
  reading_scope: full_text
---

# 竞争性自我博弈：模拟机器人涌现运动技能

博客介绍在 MuJoCo 模拟环境中让多个 3D 机器人进行相扑、追逐、足球等对抗游戏，每个智能体用 Proximal Policy Optimization 独立训练，奖励从辅助探索的稠密奖励逐步退火为零，只按胜负计分。智能体由此涌现出擒抱、下蹲、假动作、踢球、扑球等技能，无需人工专门设计环境。博客当时还报告了迁移学习（在未见过风力扰动时保持站立）和对付过拟合的方法：让智能体对抗多个并行训练及早期策略组成的对手集合。

**阅读价值：**可了解自我博弈如何通过简单目标加竞争压力涌现复杂行为，以及用多样化对手集合缓解针对特定对手过拟合的实操做法；博客当时开源了 MuJoCo 环境和已训练策略，可用于复现实验。

**证据与限制：**结果基于模拟的 MuJoCo 环境和简单对抗任务，属当时实验报告，未涉及真实机器人或临床验证；智能体行为复杂度仍受任务设置影响。

[原文](https://openai.com/index/competitive-self-play)
