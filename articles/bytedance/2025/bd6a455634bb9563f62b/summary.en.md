---
article_id: bd6a455634bb9563f62b
source_content_hash: aac12ce29857c3dcb5232caec80079d0126c8eade04d96d3c3754873bc91f9ee
source_summary_hash: 0ce51bccfdae0327b382841ed79535b6ebf77ea11486a28de27854a6416adac6
generated_at: '2026-12-16T12:54:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: By employing model-centric data and training parameter configurations,
  the open-source 4B-parameter model Qwen3-4B achieved accuracies
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:05+00:00'
  input_hash: 8c1c110a883409f5fce61a73ee08330f2c5aeb0b0cfc94f70adcf2475e1aa6c0
---

# POLARIS: A Model-Adaptive Reinforcement Learning Recipe for Small Models

POLARIS, developed by ByteDance Seed with the University of Hong Kong and Fudan University, dynamically selects difficult samples and adjusts sampling temperatures for each target model, while using YaRN length extrapolation and multi-stage long-context RL. After 700 RL steps, Qwen3-4B reached 79.4% on AIME25 and 81.2% on AIME24, which the team describes as close to Qwen3-235B. For responses exceeding 32K tokens, YaRN raised accuracy from 26% to above 50%; the methodology, data, code, and models were open-sourced.

## Practical use

It supplies reproducible methods for updating data difficulty, defining and dynamically adjusting temperature regimes, applying RoPE extrapolation, and selecting training lengths for small-model mathematical-reasoning RL experiments.

## Evidence and limitations

Conclusions are based mainly on three models, five reasoning benchmarks, and specific long-text samples. Comparable AIME performance does not imply equivalent general capability. Optimal temperatures, first-stage lengths, and data distributions vary by model, and the team explicitly states that no universal hyperparameter exists.

[Source](https://seed.bytedance.com/en/blog/seed-s-open-source-rl-recipe-makes-4b-model-rival-235b-on-math-reasoning)
