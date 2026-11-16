---
article_id: 6d3798dfec3a3aabb7d2
source_content_hash: a526166faa2d8c06e3b919482fae69030d26026d6b6eb59ed5f10afa9b2ce693
generated_at: '2026-11-16T13:01:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a526166faa2d8c06e3b9
source_anchor: Qwen2-Math is a series of specialized math language models built upon
  the Qwen2 LLMs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:51+00:00'
  source_content_hash: a526166faa2d8c06e3b919482fae69030d26026d6b6eb59ed5f10afa9b2ce693
  reading_scope: full_text
---

# Qwen2-Math：面向数学推理的专用模型系列

Qwen2-Math 是建立在 Qwen2 基础模型上的数学专用系列，包括 Qwen2-Math 及 1.5B、7B、72B 的 Instruct 版本。博客报告称，Qwen2-Math-72B-Instruct 在多项数学基准上超过 GPT-4o、Claude-3.5-Sonnet、Gemini-1.5-Pro 和 Llama-3.1-405B；训练使用数学语料预训练，并结合数学奖励模型、拒绝采样监督微调和 GRPO 强化学习。评测覆盖 GSM8K、MATH、MMLU-STEM、CMATH、OlympiadBench、CollegeMath、AIME2024、AMC2023 等中英文任务。

**阅读价值：**可用于数学题求解、竞赛题推理评测，以及研究奖励模型、拒绝采样和 GRPO 对数学推理的影响；博客还展示了若干 IMO、Baltic Way 等题目的模型解答案例。

**证据与限制：**博客明确说明该系列当时主要支持英语，双语模型计划后续发布。案例解答均由模型直接生成，官方不保证推理过程或结论正确；基准结果属于模型自报评测，不能替代独立验证。

[原文](https://qwenlm.github.io/blog/qwen2-math)
