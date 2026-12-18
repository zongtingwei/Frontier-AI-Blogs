---
article_id: d82bfc8fbf3b10a12df7
source_content_hash: f1f9dbe4162a99115e7e777723af02558bc1f9d12db7a417ccf89df523177004
generated_at: '2026-12-18T01:57:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f1f9dbe4162a99115e7e
source_anchor: We’ve used these environments to train models which work on physical
  robots.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:25+00:00'
  source_content_hash: f1f9dbe4162a99115e7e777723af02558bc1f9d12db7a417ccf89df523177004
  reading_scope: full_text
---

# OpenAI 发布八个机器人研究仿真环境与 Hindsight Experience Replay 实现

博客介绍 OpenAI 开源了八个基于 MuJoCo 和 Gym 的机器人仿真环境（四个基于 Fetch 平台、四个基于 ShadowHand），并附 Baselines 版 Hindsight Experience Replay（HER）实现，均来自其过去一年的研究，用于训练可在实体机器人上工作的模型。环境默认使用稀疏奖励（未达成目标为 -1，达成后为 0），每环境另含稠密奖励版本。实验显示，DDPG + HER 在稀疏奖励下显著优于其他配置，在该任务上成功学到策略，而纯 DDPG 基本无法学习。

**阅读价值：**可在 Gym 中直接使用这些比旧有 MuJoCo 连续控制环境更难的目标导向操作任务；博客还列出九项改进 HER 的研究方向（如自动事后目标选择、无偏 HER、HER 与 HRL 或 on-policy 算法结合），可作研究选题参考，并说明 goal 环境对 Gym API 的兼容性改动与代码用法。

**证据与限制：**文中结果为仿真环境中的评测；官方称已用这些环境训练出能在实体机器人上工作的模型，但博客未给出具体实体机器人数据。结论基于 DDPG+HER 对比实验，适用于该发布的任务集合，不必然推广到其他 RL 场景。

[原文](https://openai.com/index/ingredients-for-robotics-research)
