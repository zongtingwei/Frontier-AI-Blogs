---
article_id: eb674100bb687fff7643
source_content_hash: 831db29b1f38f78c0733ae7fe18bcf49e48b6c29564ff1e83bf3ccaeec62d0e3
generated_at: '2026-12-18T01:55:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 831db29b1f38f78c0733
source_anchor: GPT‑6 Astra took 50% less time to finish complex tasks vs. GPT‑5.6
  Sol
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:37+00:00'
  source_content_hash: 831db29b1f38f78c0733ae7fe18bcf49e48b6c29564ff1e83bf3ccaeec62d0e3
  reading_scope: full_text
---

# Basis 官方案例：GPT-6 Astra 完成税务工作簿速度提升一倍

Basis 在其智能体中对比了 GPT-6 Astra 与 GPT-5.6 Sol：完成含 50 个标签页的复杂税务工作簿时，GPT-6 Astra 耗时减少约 50%，内部评测分数提升约 20%。该公司让模型按任务难度动态调整推理量，并保持缓存完整，从而降低成本与响应时间。模型还能从更宽的上下文推断用户意图（如何时提问、标注假设、遵循模板），减少为单个场景编写规则的需要。

**阅读价值：**了解在长任务智能体场景中，通过对比测试和动态调整推理力度来评估模型效率与成本的具体做法，可参考其评测维度：是否遵循模板、查证一手税务资料、自查结果。

**证据与限制：**数据来自 Basis 的内部评测与单一工作簿任务，属企业自报结果，仅反映其智能体场景，不代表通用能力；20% 为近似值；博客未提供第三方验证。

[原文](https://openai.com/index/basis-tax-workbook-with-astra)
