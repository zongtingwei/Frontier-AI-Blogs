---
article_id: e5838d162a66e8a61243
source_content_hash: 0ce776513c241c5d5a72435b272637cc7711f37944c148443eb4d94b1471c41e
generated_at: '2026-12-18T02:47:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0ce776513c241c5d5a72
source_anchor: outperforms our 12B model trained only with supervised learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:16+00:00'
  source_content_hash: 0ce776513c241c5d5a72435b272637cc7711f37944c148443eb4d94b1471c41e
  reading_scope: full_text
---

# 用人类反馈强化学习训练文本摘要模型

博客介绍 OpenAI 当时用基于人类反馈的强化学习（RLHF）训练摘要模型：先收集约 65K 条摘要两两比较数据训练奖励模型，再用 PPO（含 KL 惩罚、共 100 万 episodes）微调 GPT-3 风格模型。结果显示 1.3B 参数的模型优于仅用监督学习训练的 12B 模型，且在 Reddit TL;DR 上训练的模型无需再微调即可迁移到 CNN/DailyMail 新闻摘要。数据质量方面，官方报告雇用约 80 名按小时计酬的承包标注员，并通过培训、界面和一致性监控保证标注质量。

**阅读价值：**可作为 RLHF 训练流程的具体参考，包括奖励模型训练、PPO 优化、KL 系数调节过拟合以及标注数据质量控制的做法；其迁移实验说明该技能不局限于训练数据域。

**证据与限制：**结果基于人工标注偏好评估而非客观指标；控制摘要长度后 6.7B 模型的偏好率从 70% 降到 65%，说明部分收益来自长度偏好。官方报告模型仍会生成不准确摘要，完美 overall 评分仅占 45%，未达人类水平；数据源自审核有限的 Reddit 帖子，可能产生带偏见或冒犯性的摘要；RL 微调 6.7B 模型约需 320 GPU-days，且该博客反映当时的研究状态。

[原文](https://openai.com/index/learning-to-summarize-with-human-feedback)
