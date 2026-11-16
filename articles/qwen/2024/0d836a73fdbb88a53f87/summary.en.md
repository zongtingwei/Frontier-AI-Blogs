---
article_id: 0d836a73fdbb88a53f87
source_content_hash: 5737be5e3216798db03a06238d8674ee2d40fb19f094ae0aeb6947cd98e9b800
source_summary_hash: 7a3ce9a04757ee85d5f75bc44dff1fdedf980301d9cf6ee46b660cfde3c67f02
generated_at: '2026-11-16T12:47:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The size of the pre-training dataset is expanded from 7 trillion tokens
  to a maximum of 18 trillion
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:31+00:00'
  input_hash: 895f183914d7f01b4381676cf7fe508dbc02f576f9974a3b11b5ed28f758cd51
---

# Qwen2.5-LLM Release: Seven Open Models from 0.5B to 72B with Benchmarks

The blog introduces the Qwen2.5 language model series, open-sourcing seven sizes (0.5B/1.5B/3B/7B/14B/32B/72B), with the pre-training dataset expanded from Qwen2's 7 trillion tokens up to 18 trillion. Official evaluations show the Qwen2.5-72B base model at MMLU 86.1 and MATH 62.1, and the Instruct version at MATH 83.1, LiveCodeBench 55.5, and Arena-Hard 81.2; long-text generation improved from about 1K to over 8K tokens, with most models supporting 128K context. The blog also reports multilingual instruction following, knowledge benchmarks (AMMLU, JMMLU, etc.), and BLEnD cultural understanding results.

## Practical use

Provides complete parameter tables (context length, licenses), cross-model comparisons of Base and Instruct models per size on the same benchmarks, and the evaluation position of API models like Qwen-Turbo, useful for open-model replacement or deployment decisions.

## Evidence and limitations

All scores are officially self-reported, including comparisons against GPT-4o-mini and Llama-3 under the team's chosen settings; 72B and 3B use the Qwen License and Qwen Research License, not all Apache 2.0; the extended MGSM8K and multilingual IFEval are internally translated benchmark sets.

[Source](https://qwenlm.github.io/blog/qwen2.5-llm)
