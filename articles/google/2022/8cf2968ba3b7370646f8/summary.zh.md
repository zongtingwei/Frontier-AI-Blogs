---
article_id: 8cf2968ba3b7370646f8
source_content_hash: 1eacd3ad8ccf97fd46d2e5b36ec779bdf7cf1f4cb1e32ed4dde963700c0172db
generated_at: '2026-11-16T11:07:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1eacd3ad8ccf97fd46d2
source_anchor: Sparrow provides a plausible answer and supports it with evidence 78%
  of the time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:13+00:00'
  source_content_hash: 1eacd3ad8ccf97fd46d2e5b36ec779bdf7cf1f4cb1e32ed4dde963700c0172db
  reading_scope: full_text
---

# Sparrow：基于人类反馈训练更安全的对话智能体

博客介绍DeepMind的研究模型Sparrow，一个可通过Google检索互联网证据来回答问题的对话智能体，用基于人类偏好反馈的强化学习训练，并设有“不要威胁性言论”“不得自称人类”等初始规则及独立的规则违反判定模型。据研究参与者评估，Sparrow在事实性问题上78%的情况给出合理且有证据支持的回答；对抗性探测下其违规率为8%，而原始基线对话模型的违规率约为其3倍。

**阅读价值：**展示了用偏好反馈和规则模型约束对话智能体行为的训练机制，对研究安全对齐方法有参考价值。

**证据与限制：**Sparrow是研究性概念验证，仍会幻觉事实、离题或违规；规则集为初步版本，研究仅覆盖英语，其他语言和文化场景的结果尚未验证。

[原文](https://deepmind.google/blog/building-safer-dialogue-agents)
