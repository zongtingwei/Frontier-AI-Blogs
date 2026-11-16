# Qwen3.7-Max Release: A Flagship Model for Agent Scenarios

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-20

The blog introduces Qwen3.7-Max, positioned as a foundation model for coding, office automation, and long-horizon autonomous execution, available via the Alibaba Cloud Model Studio API. Vendor-reported benchmarks show competitive results against peer models on SWE-Pro (60.6), MCP-Mark (60.8), and GPQA Diamond (92.4). It showcases an approximately 35-hour autonomous kernel-optimization task with 1,158 tool calls that achieved a 10.0x geometric-mean speedup of the SGLang Extend Attention kernel on T-Head PPU hardware unseen during training; it also cites a YC-Bench simulation reporting $2.08M in revenue and RL training that self-evolved 13 anti-reward-hacking rules.

## Practical use

Readers learn Qwen3.7-Max's agent positioning, official benchmark data, and access methods; the post includes setup examples for Claude Code, OpenClaw, and Qwen Code, recommends the preserve_thinking feature for agent tasks, and breaks the 35-hour kernel case into a five-stage optimization path useful as a reference for long-horizon autonomous agent behavior.

## Evidence and limitations

All performance figures are vendor-reported, with some benchmarks (QwenWebDev, CoWorkBench, QwenWorldBench) being internal; kernel results rest on specific test conditions (e.g., H100, 500-tool-call cap) and may not generalize to other hardware or settings. The revenue simulation and RL monitoring findings come only from official descriptions without independent verification, and cross-framework generalization claims rely on their own evaluations.

[Source](https://qwen.ai/blog?id=qwen3.7)
