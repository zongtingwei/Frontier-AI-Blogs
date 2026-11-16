---
article_id: 65a2219ebf0b83b43a0d
source_content_hash: 91e4890b448d844a6b63519cf2eb141227f4da6c88ba0d2f2bc5f1707b42eaed
generated_at: '2026-11-16T11:06:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 91e4890b448d844a6b63
source_anchor: some agents learn to transport goods between these areas to “buy low
  and sell high”
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  source_content_hash: 91e4890b448d844a6b63519cf2eb141227f4da6c88ba0d2f2bc5f1707b42eaed
  reading_scope: full_text
---

# 多智能体强化学习中的自发以物易物行为（Fruit Market 环境）

DeepMind 博客介绍其论文构建的多智能体环境 Fruit Market：智能体在物理环境中生产、消费苹果和香蕉并相互交易，每种水果的生产专长与偏好错开，使交易对双方都有利。实验显示深度强化学习智能体学会了交易，其行为对供需变化的反应符合微观经济学理论预测；在水果分区域生长的场景中，出现了反映当地资源丰度的价格区域，部分智能体学会跨区域运货套利。该环境计划随 Melting Pot 环境套件的下一版本发布。

**阅读价值：**为多智能体强化学习研究提供贸易、议价、专业化等经济行为的模拟环境，可用于研究智能体如何从经验学习经济决策，也可作为基于智能体的计算经济学研究工具；复现可使用 Melting Pot 中的环境。

**证据与限制：**结论来自仿真环境，环境规则（两类水果、错开的专长与偏好）较简化，与真实经济行为有距离；观察到的“理性决策”是模型行为与理论曲线的吻合，属参考价值，不能直接推断真实市场机制。

[原文](https://deepmind.google/blog/emergent-bartering-behaviour-in-multi-agent-reinforcement-learning)
