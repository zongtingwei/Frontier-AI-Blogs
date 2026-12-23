---
article_id: 128d9fec8fc1d2ad61bb
source_content_hash: a77f57fb853afd3163cfa2710852c542b38476fc8ff89959287092fb34f91b6f
generated_at: '2026-12-23T01:39:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a77f57fb853afd3163cf
source_anchor: We describe the main alignment interventions we use in Claude's training.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:20+00:00'
  source_content_hash: a77f57fb853afd3163cfa2710852c542b38476fc8ff89959287092fb34f91b6f
  reading_scope: full_text
---

# Anthropic 对齐训练干预措施总览：从预训练过滤到两阶段 RL

博客介绍 Anthropic 用于 Claude 对齐训练的干预措施：预训练阶段过滤可能引发失配行为的数据，SFT 阶段使用宪法相关合成文档、对齐示范转录并过滤失配转录，RL 分为能力导向的 Phase 1 和行为与对齐导向的 Phase 2，配合 LLM graders、偏好模型及行为奖励。官方报告这些措施在多项对齐评测上有改善，但评测方法并不完善。

**阅读价值：**了解前沿模型对齐训练的完整流程设计，包括数据过滤类别、SFT 数据构成、RL 环境质量监控与奖励设计等具体做法，可用于参考对齐训练的系统架构。

**证据与限制：**官方声明这是当前方法的快照而非规范性指南，干预措施会随代际变化；评测指标不完美；数据过滤只能减少而非完全消除失配行为；训练历史中存在 CoT 泄露等已知缺陷，具体有效性证据来自其内部评测。

[原文](https://alignment.anthropic.com/training/interventions)
