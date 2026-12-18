---
article_id: 2d6c85bd3e8673cf6c78
source_content_hash: e7e1e5e691fa076d6c59e5322a82d43807bfc285c0ba1243c84bc1ea7dd3e5a2
generated_at: '2026-12-18T01:57:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e7e1e5e691fa076d6c59
source_anchor: we randomize a large set of ninety-five properties that determine the
  dynamics of the environment
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:29+00:00'
  source_content_hash: e7e1e5e691fa076d6c59e5322a82d43807bfc285c0ba1243c84bc1ea7dd3e5a2
  reading_scope: full_text
---

# OpenAI 机器人从仿真到现实：动力学随机化与 HER 方法

博客介绍了两种完全在仿真中训练、部署到实体机器人的技术。动力学随机化在训练时随机化95项环境属性（如连杆质量、摩擦、动作延迟、观测噪声），训练的 LSTM 策略可推动冰球并适应未知真实动力学；前馈网络则在该任务上失败。另一个端到端 RL 系统将视觉直接映射为动作，使用 HER 算法从二元奖励中学习，配合 actor-critic 非对称信息结构与视觉域随机化，实现抓取放置任务。

**阅读价值：**了解无需精确匹配真实外观或动力学的仿真训练方法，包括 dynamics randomization 与 HER 的具体实现细节（如 critic 使用完整状态、actor 仅用 RGB 与深度数据），以及闭环机器人控制的设计思路。

**证据与限制：**两种方法提高计算成本：动力学随机化使训练慢约3倍，从图像学习比从状态学习慢约5–10倍。博客介绍的是当时 OpenAI 的研究结果，任务为推冰球等简单任务，作者对通用机器人路线的判断属其观点。

[原文](https://openai.com/index/generalizing-from-simulation)
