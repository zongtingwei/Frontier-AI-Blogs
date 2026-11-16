# Qwen3-Coder-Next: Pushing Small Hybrid Models on Agentic Coding

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-03

Qwen3-Coder-Next is an open-weight coding model built on Qwen3-Next-80B-A3B-Base (hybrid attention plus MoE, 3B active parameters), targeted at coding agents and local development. The training pipeline scales agentic training signals via continued pretraining on verifiable coding tasks in executable environments, high-quality trajectory SFT, domain expert training, and distillation, emphasizing long-horizon reasoning, tool use, and recovery from execution failures. The vendor reports over 70% on SWE-Bench Verified with the SWE-Agent scaffold, improved SWE-Bench Pro scores with more agent turns, and efficiency on par with models having 10–20x more active parameters.

## Practical use

Useful for evaluating the feasibility and cost-benefit tradeoffs of small-active-parameter MoE models for locally deployed coding agents; its agentic training recipe (executable environment feedback, expert distillation) is a reference for training coding agents; reported results on SWE-Bench, TerminalBench 2.0, and Aider enable horizontal comparison.

## Evidence and limitations

Main data comes from vendor-reported benchmarks and official claims; test configurations, scaffold versions, and baseline comparison conditions need verification against the technical report. The 'comparable to larger models' claim is based on specific benchmarks and does not generalize to all tasks, and the vendor itself notes room for improvement.

[Source](https://qwen.ai/blog?id=qwen3-coder-next)
