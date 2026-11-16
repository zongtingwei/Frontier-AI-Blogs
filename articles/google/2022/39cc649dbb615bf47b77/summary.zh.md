---
article_id: 39cc649dbb615bf47b77
source_content_hash: 71f8338ab7e93b4460520af0f0a6d42c4334e26a766a9a843c1db0095ec13934
generated_at: '2026-11-16T11:07:05+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 71f8338ab7e93b446052
source_anchor: achieving 92%the performance of humans in similar conditions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:05+00:00'
  source_content_hash: 71f8338ab7e93b4460520af0f0a6d42c4334e26a766a9a843c1db0095ec13934
  reading_scope: full_text
---

# 在视频游戏世界中构建可交互智能体

DeepMind 博客介绍其在视频游戏“游戏屋”环境中训练能理解人类模糊指令的多模态交互智能体的研究框架：先通过模仿人类间互动建立行为先验，再经人类反馈训练奖励模型并用强化学习优化智能体。项目收集了智能体与数百名参与者超过25年的实时互动数据；经RL训练的智能体在5分钟实时人类评测中达到人类类似条件下表现的92%，迭代人类反馈与RL循环后，某些复杂指令（如搭塔）上智能体平均表现超过人类玩家。

**阅读价值：**展示了以人类偏好为奖励、在开放式具身环境中训练交互智能体的完整流程（模仿—反馈—RL），对研究人机交互智能体和对齐训练方法有直接参考价值。

**证据与限制：**92%等数据来自该博客报告的特定评测条件，属当时官方结果；研究处于早期阶段，环境为专门设计的游戏屋，不能直接推广到实际产品或机器人助手。

[原文](https://deepmind.google/blog/building-interactive-agents-in-video-game-worlds)
