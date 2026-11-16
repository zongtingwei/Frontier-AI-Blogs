# Qwen1.5-MoE: Matching 7B Model Performance with One-Third Activated Parameters

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-28

Qwen1.5-MoE-A2.7B uses fine-grained experts, upcycling initialization, and shared plus routing experts, with 14.3B total parameters and 2.7B activated parameters. The blog reports performance close to 7B models on MMLU, GSM8K, HumanEval, and multilingual evaluations, 75% lower training cost than Qwen1.5-7B, and about 1.74x faster inference on one A100-80G GPU.

## Practical use

It can support research on sparse MoE architecture, expert routing, and converting an existing dense model, and provides source-installation and vLLM deployment examples.

## Evidence and limitations

The performance, cost, and speed figures come from the blog's stated benchmarks and a single A100-80G test; chat-model improvements remain open, and the results may not generalize to all hardware, tasks, or deployments.

[Source](https://qwenlm.github.io/blog/qwen-moe)
