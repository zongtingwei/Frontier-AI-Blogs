---
article_id: acd6abaea30b308f49a4
source_content_hash: f9dd58bdbd39c506557a82c7581aff9be3b5ffa32a4251e8fed41ea2e1991d2f
generated_at: '2026-12-19T06:33:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f9dd58bdbd39c506557a
source_anchor: test time you only get about 18 hours (1 million timesteps) on each
  never-before-seen level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:51+00:00'
  source_content_hash: f9dd58bdbd39c506557a82c7581aff9be3b5ffa32a4251e8fed41ea2e1991d2f
  reading_scope: full_text
---

# OpenAI Retro Contest：以刺猬索尼克测试强化学习泛化能力

博客介绍 OpenAI 推出的迁移学习竞赛：参赛者用《刺猬索尼克》系列游戏关卡作训练集，算法在从未见过的自建测试关卡上评估，测试时每个关卡仅有约18小时（100万时间步）预算。比赛时间为4月5日至6月5日。官方基线显示，即使使用迁移学习，强化学习算法仍远低于人类成绩；预训练加微调使 PPO 在测试关卡上的成绩接近翻倍。同期发布 Gym Retro 平台（含30款 SEGA Genesis 与62款 Atari 2600 游戏）、技术报告、retro-baselines 代码及人类通关录像数据集。

**阅读价值：**可用于了解当时强化学习泛化基准的设计思路、PPO 迁移学习基线结果、Gym Retro 平台的接入方式，以及从人类录像采样随机起点或模仿学习的研究做法。

**证据与限制：**内容反映2018年竞赛当时的状态，Gym Retro 为 beta 版；基线结果仅限报告中的 Rainbow DQN、PPO、JERK 与人类对照，算法表现远低于人类；迁移学习有效结论限于 PPO 在该基准上的测试，不推广到其他任务。

[原文](https://openai.com/index/retro-contest)
