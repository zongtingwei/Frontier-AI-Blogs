---
article_id: a01aee818330be8c2154
source_content_hash: b0f54a0a1a1bfdfa71df4fffa5794d17b63787e23a3df9f013a10a0aa37bd114
generated_at: '2026-12-17T05:38:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b0f54a0a1a1bfdfa71df
source_anchor: Labs rarely share this kind of data, and Jakub’s article is a valuable
  contribution
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:38:53+00:00'
  source_content_hash: b0f54a0a1a1bfdfa71df4fffa5794d17b63787e23a3df9f013a10a0aa37bd114
  reading_scope: full_text
---

# Anthropic 首席科学家 Jared Kaplan 论预训练损失作为前沿限速指标的优劣

博客回应 OpenAI 首席科学家 Jakub Pachocki 以预训练损失（perplexity）作为前沿限速共同指标的提议，并公开 Anthropic 的预训练损失曲线及内部 AECI 能力指数数据。作者指出损失的三个缺陷：无法反映大规模 RL 带来的能力跃升（如 o3 损失 0.902 但 AECI 达 149，高于损失更低的 GPT-4.5 的 137）、容易被合理训练选择“刷高”而实际模型不变弱、且只限制预训练会把实验室推向更依赖 RL 的路线。作者还说明本年多数 Claude 模型训练算力低于 1e26 FLOPs，提出限速应组合多项指标并配合嵌入式独立评估者。

**阅读价值：**了解预训练损失作为限速指标的具体优缺点、损失与能力指数脱节的实例数据，以及“多预训练、少 RL 可能更安全”的三条初步证据与 CoT 可监控性讨论，可用于评估 AI 前沿限速政策的设计。

**证据与限制：**文中模型能力对比基于 Anthropic 内部 AECI 与公开 ECI，两实验室损失数据集和单位不同不可直接比较；对齐相关结论（如 RL 优化导致 score-seeking、CoT 可读性变化）均为初步和间接证据，作者自述尚无成熟的对齐科学。

[原文](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
