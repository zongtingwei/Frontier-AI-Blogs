---
article_id: 1c2f4e3b793a65d05a04
source_content_hash: fe916dc4018a7e1537f05ce68938c5630a598b6d2431154b39da0615d197fbd5
source_summary_hash: 29877f515f9e01072ea9696a3f101ca6ba4e05c73ed23341dffb34eabcd1eade
generated_at: '2026-11-16T08:45:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a 35-hour, fully autonomous kernel optimization run comprising over
  1,000 tool calls
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:51+00:00'
  input_hash: 040a1d4d374e945617b8c5f1054f672f84ef587923a722aebf3660d2ebd5ac30
---

# Qwen3.7-Max Release: A Flagship Model for Agent Scenarios

The blog introduces Qwen3.7-Max, positioned as a foundation model for coding, office automation, and long-horizon autonomous execution, available via the Alibaba Cloud Model Studio API. Vendor-reported benchmarks show competitive results against peer models on SWE-Pro (60.6), MCP-Mark (60.8), and GPQA Diamond (92.4). It showcases an approximately 35-hour autonomous kernel-optimization task with 1,158 tool calls that achieved a 10.0x geometric-mean speedup of the SGLang Extend Attention kernel on T-Head PPU hardware unseen during training; it also cites a YC-Bench simulation reporting $2.08M in revenue and RL training that self-evolved 13 anti-reward-hacking rules.

## Practical use

Readers learn Qwen3.7-Max's agent positioning, official benchmark data, and access methods; the post includes setup examples for Claude Code, OpenClaw, and Qwen Code, recommends the preserve_thinking feature for agent tasks, and breaks the 35-hour kernel case into a five-stage optimization path useful as a reference for long-horizon autonomous agent behavior.

## Evidence and limitations

All performance figures are vendor-reported, with some benchmarks (QwenWebDev, CoWorkBench, QwenWorldBench) being internal; kernel results rest on specific test conditions (e.g., H100, 500-tool-call cap) and may not generalize to other hardware or settings. The revenue simulation and RL monitoring findings come only from official descriptions without independent verification, and cross-framework generalization claims rely on their own evaluations.

[Source](https://qwen.ai/blog?id=qwen3.7)
