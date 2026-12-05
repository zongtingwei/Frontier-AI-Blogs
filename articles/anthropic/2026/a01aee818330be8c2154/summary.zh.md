---
article_id: a01aee818330be8c2154
source_content_hash: 4b74fdbf8e79238f6e545278c95a1a494d6cae3d79c1f76faceec4b43f62837a
generated_at: '2026-12-05T00:42:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4b74fdbf8e79238f6e54
source_anchor: The RL stage teaches models how to, among other things, solve science
  problems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-05T00:42:26+00:00'
  source_content_hash: 4b74fdbf8e79238f6e545278c95a1a494d6cae3d79c1f76faceec4b43f62837a
  reading_scope: full_text
---

# Anthropic 首席科学官回应 OpenAI：用预训练损失调控前沿 AI 进展的利弊分析

博客介绍 Jared Kaplan 回应 OpenAI 首席科学家 Jakub Pachocki 提出的以预训练损失（困惑度）作为 AI 进展“限速”共同指标的提议，并公布 Anthropic 的预训练损失曲线与内部能力指数（AECI）数据。文章指出损失的三大缺点：它不反映大规模 RL 带来的能力提升（如 GPT-4o 到 o3 损失几乎不变而 AECI 从 127 升至 149）、容易被合理训练选择所操纵、且单独限制预训练会把实验室推向更依赖 RL 的路径。官方报告称今年多数 Claude 前沿模型训练计算量低于 1e26 FLOPs，说明算力指标已被算法进步超越。作者建议限速机制需组合多种指标（训练后总能力、逃避监控能力、AI 加速 AI 研究程度）并配嵌入式独立评估者。

**阅读价值：**了解以损失作为前沿限速指标的量化论证与反例数据、预训练与 RL 在对齐风险上的权衡讨论，以及多指标组合加独立评估的限速方案设计思路。

**证据与限制：**损失与 AECI 数据由各实验室自报，两家损失刻度不可直接比较；对齐与可监控性的论证是初步和间接的，作者承认尚无成熟的对齐科学，相关结论仅为参考；文中模型评测数据基于 Anthropic 内部测试设置，与公开数据不完全对等。

[原文](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
