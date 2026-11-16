---
article_id: fc9d0112af6593e255a0
source_content_hash: 9bf0828c78303dd5f2bd6e9c29c482af7c3cf6bbd9c0b1adc653e0ed8f1cb33d
source_summary_hash: da79cba2974955f255b15ced21a13b70d3ead30cb66076589bdde43333d1717f
generated_at: '2026-11-16T13:02:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen1.5-MoE-A2.7B contains only 2.0 billion non-embedding parameters
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:51+00:00'
  input_hash: a79681ce939c81916ac316b114dd7f16715774bcfc39ad5e83c91babdb690aa7
---

# Qwen1.5-MoE: Matching 7B Model Performance with One-Third Activated Parameters

Qwen1.5-MoE-A2.7B uses fine-grained experts, upcycling initialization, and shared plus routing experts, with 14.3B total parameters and 2.7B activated parameters. The blog reports performance close to 7B models on MMLU, GSM8K, HumanEval, and multilingual evaluations, 75% lower training cost than Qwen1.5-7B, and about 1.74x faster inference on one A100-80G GPU.

## Practical use

It can support research on sparse MoE architecture, expert routing, and converting an existing dense model, and provides source-installation and vLLM deployment examples.

## Evidence and limitations

The performance, cost, and speed figures come from the blog's stated benchmarks and a single A100-80G test; chat-model improvements remain open, and the results may not generalize to all hardware, tasks, or deployments.

[Source](https://qwenlm.github.io/blog/qwen-moe)
