---
article_id: b175a3b2425ce43a4ac5
source_content_hash: 2ea0a7a925096fa7c614d493fb15031bbd23ee40bf72511299299fa09cdd85a7
generated_at: '2026-11-16T11:06:27+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2ea0a7a925096fa7c614
source_anchor: Playing roughly 700,000 unique games in 4,000 unique worlds within
  XLand, each agent in the final generation experienced 200 billion training steps
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:27+00:00'
  source_content_hash: 2ea0a7a925096fa7c614d493fb15031bbd23ee40bf72511299299fa09cdd85a7
  reading_scope: full_text
---

# XLand 开放式训练催生通用能力智能体

博客介绍 DeepMind 论文《Open-Ended Learning Leads to Generally Capable Agents》与 3D 多人游戏环境 XLand。智能体使用带注意力机制的神经网络（GOAT），训练任务由动态任务生成配合种群训练（PBT）自动调整，多代训练相互接力。最终一代智能体在 4000 个世界、约 70 万种游戏中经历了 2000 亿训练步，在包括捉迷藏、夺旗等未见过的人类设计任务上表现出零样本泛化，并出现实验、工具使用等通用启发式行为。

**阅读价值：**展示了开放式任务生成与多代训练结合的训练框架及按百分位评估泛化能力的方法，可供研究通用强化学习智能体参考。

**证据与限制：**结果限于 XLand 任务空间内的评测；泛化与协作行为多为观察性发现，博客指出难以判断其意图性，30 分钟微调优势仅见于论文中的特定任务。

[原文](https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play)
