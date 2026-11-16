# Qwen3.8-Max Released: Coding and Collaboration Demonstrations

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-03

The Qwen team introduced Qwen3.8-Max, a model based on the Qwen 3.5 architecture with 2.4 trillion parameters (95B active), calling it the most capable model in the Qwen family and announcing plans to release its weights on Hugging Face and ModelScope one week later. The blog presents three autonomous coding cases: building a self-evolving engineering framework over more than 10 days, reaching 265 commits, 127 PRs and 151 issues as of July 30, 2026; reproducing the experiments in “Unified Data Selection for LLM Reasoning” from scratch using only the paper and exceeding the original method by 2.7 percentage points on AIME24; and entering a Tianchi multimodal dialogue intent recognition competition within 24 hours, improving accuracy from 0.60 to 0.853 and outperforming 458 of 526 human teams. Other sections cover a reinforcement learning system for real workflows, chip design that reduced a GCD/RSA accelerator from 8,298 gates to 678, a 365-day e-commerce operations simulation with a final balance of ¥416,252—38% above runner-up GLM 5.2—and multimodal agent benchmark results.

## Practical use

The post provides the team's reported results for coding, long-horizon tasks and multimodal agent benchmarks, including PaperBench 93.0 and OSWorld-Verified 86.1. It also includes complete API configuration examples, covering three reasoning_effort settings, OpenAI/Anthropic protocol compatibility and use in Claude Code, Codex, Qoder and Qwen Code.

## Evidence and limitations

All results are vendor-reported, and some evaluations use internally developed benchmarks, including QwenSWEBench, RecreationBench and E-Commerce Bench; Fable5 results in third-party evaluations may involve fallback behavior. The competition results, experiment reproductions and workflow demonstrations are each one-off official reports that cannot be independently verified, while some user feedback is qualitative.

[Source](https://qwen.ai/blog?id=qwen3.8)
