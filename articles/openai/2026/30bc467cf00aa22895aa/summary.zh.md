---
article_id: 30bc467cf00aa22895aa
source_content_hash: 71cf53ba942bcf2d6f27243d178fa542b88e65b6d799852a22185e25bb1103c3
generated_at: '2026-12-19T06:30:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 71cf53ba942bcf2d6f27
source_anchor: optimized it to 97% of roofline in 28 hours
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:13+00:00'
  source_content_hash: 71cf53ba942bcf2d6f27243d178fa542b88e65b6d799852a22185e25bb1103c3
  reading_scope: full_text
---

# OpenAI 与 Etched 合作：用模型自动开发与优化新硬件推理内核

博客介绍 OpenAI 与 Etched 的合作：在仅提供 Etched 编程模型与架构文档、且该架构不在模型训练数据中的情况下，模型在 28 小时内写出数值准确的 Kimi-K3 Gated MLA 内核并优化到 97% roofline。基于工程师与 AI 智能体已优化的实现，模型在 30 小时内将 Kimi-K3-2.8T 每芯片 prefill 吞吐提升 14.2%，并为 DeepSeek-V3.1 671B 在并发 C=1、C=16、C=256 下分别提升 decode 性能 27%、49%、116%，Kimi KDA Decode 内核在并发 8 下提升 21.25%。

**阅读价值：**可用于了解用 AI 模型为新硬件自动开发和优化推理内核的具体流程与量化结果，评估其在异构计算平台上的泛化能力，为内核工程提效提供参考基准。

**证据与限制：**结果基于 Etched 硬件与博客介绍时的特定模型版本，数值以官方报告为准；优化效果依赖实测反馈，结论为早期演示结果，未涉及训练或生产环境的长期验证。

[原文](https://openai.com/index/faster-inference-with-etched)
