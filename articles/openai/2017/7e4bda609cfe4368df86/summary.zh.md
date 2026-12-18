---
article_id: 7e4bda609cfe4368df86
source_content_hash: bb78639108f90ceef731a93c12cbf6a18f4f19b971159862ddbf59c68858297d
generated_at: '2026-12-18T02:47:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bb78639108f90ceef731
source_anchor: given sufficient compute. In the span of a month
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:43+00:00'
  source_content_hash: bb78639108f90ceef731a93c12cbf6a18f4f19b971159862ddbf59c68858297d
  reading_scope: full_text
---

# OpenAI 详细介绍 Dota 2 1v1 自对弈机器人进展

博客介绍 OpenAI 通过自我对弈在约一个月内将 Dota 2 1v1 机器人从勉强对抗 7.5k MMR 半职业选手提升到击败 Dendi、Sumail 等顶尖职业选手，自 3 月首次强化学习结果至 8 月 11 日胜 Dendi。机器人使用与人类相同的观察特征和 bot API 动作，在标准赛事规则下训练，并少量结合人工调整；文章还给出 TI 现场玩家发现的三类利用方法（拉野、Orb of venom 加 wind lace、一级 raze）和云端运行 Dota 的基础设施细节。

**阅读价值：**可用于了解自对弈强化学习从低水平到超越人类的提升时间线与评测方式（TrueSkill、职业选手对战记录），以及训练接口设计、奖励设置和为 5v5 做行为克隆收集 580 万局专家回放的数据管线。

**证据与限制：**仅限 1v1 场景，不涉及 5v5；智能体内部结构未公开。对局结果来自官方报告与模拟数据，玩家发现的利用手段说明机器人在偏离训练分布的情境下仍可能被击败。

[原文](https://openai.com/index/more-on-dota-2)
