---
article_id: e086cf55be87779ad561
source_content_hash: 1c740eb939ded54defc0a3a715e65f3988b1d95a58d59a316bb40f84df504dc3
generated_at: '2026-11-16T12:47:14+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1c740eb939ded54defc0
source_anchor: ProcessBench aims to measure the model ability to identify erroneous
  steps in mathematical reasoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:14+00:00'
  source_content_hash: 1c740eb939ded54defc0a3a715e65f3988b1d95a58d59a316bb40f84df504dc3
  reading_scope: full_text
---

# Qwen2.5-Math-PRM 与 ProcessBench：数学推理过程监督

博客发布用于数学推理过程监督的过程奖励模型 Qwen2.5-Math-PRM-7B 和 72B（基于 Qwen2.5-Math-Instruct 微调），以及含 3400 个测试用例的步级基准 ProcessBench，测试用例由人工专家标注错误步骤位置。官方评测显示 PRM-7B 在 BoN 评测中平均超过 maj@8 基线 1.4%，在 ProcessBench 上超过 GPT-4o 但仍低于 o1-mini；研究还指出仅用响应级 BoN 评估 PRM 存在偏差。

**阅读价值：**可了解过程奖励模型的训练与评估现状、BoN 评估的局限，以及 ProcessBench 作为步级错误识别基准的构成；模型与基准当时均开源，可用于推理过程监督研究。

**证据与限制：**评测限于竞赛级和奥赛级数学题，未涉及其他领域；PRM 属于研究参考价值，博客明确不涉及其对实际应用效果的验证；相关结论详见所附两篇论文。

[原文](https://qwenlm.github.io/blog/qwen2.5-math-prm)
