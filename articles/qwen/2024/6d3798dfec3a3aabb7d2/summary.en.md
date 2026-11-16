---
article_id: 6d3798dfec3a3aabb7d2
source_content_hash: a526166faa2d8c06e3b919482fae69030d26026d6b6eb59ed5f10afa9b2ce693
source_summary_hash: 16907d5b7dd9d978dc61cb32b294e3ec0ddf7037e0039bbb753aa1721c569c1a
generated_at: '2026-11-16T13:01:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen2-Math is a series of specialized math language models built upon
  the Qwen2 LLMs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:51+00:00'
  input_hash: 111d6f8c878135aca3dcdf9797138fd8ed16a3a5682bf23ef83b73f86714f238
---

# Introducing Qwen2-Math

Qwen2-Math is a series of mathematics-specific models built on the Qwen2 foundation, including Qwen2-Math and 1.5B, 7B, and 72B Instruct variants. The blog reports that Qwen2-Math-72B-Instruct outperformed GPT-4o, Claude-3.5-Sonnet, Gemini-1.5-Pro, and Llama-3.1-405B on several mathematical benchmarks. Training used mathematics-focused pretraining data, a math reward model, rejection-sampling supervised fine-tuning, and GRPO reinforcement learning. Evaluations covered English and Chinese tasks including GSM8K, MATH, MMLU-STEM, CMATH, OlympiadBench, CollegeMath, AIME2024, and AMC2023.

## Practical use

The models can be used for mathematical problem solving, competition-problem evaluation, and studying the effects of reward models, rejection sampling, and GRPO on mathematical reasoning. The blog also presents generated solutions to problems from IMO, Baltic Way, and other contests.

## Evidence and limitations

The blog states that the series mainly supported English at that time, with bilingual models planned later. The displayed solutions were generated without modification and are not guaranteed to be correct; the benchmark results are self-reported evaluations and require independent verification.

[Source](https://qwenlm.github.io/blog/qwen2-math)
