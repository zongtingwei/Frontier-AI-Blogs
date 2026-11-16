# Qwen3.6-Plus: Towards Real World Agents

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-02

Qwen3.6-Plus is now available via Alibaba Cloud Model Studio API with a default 1M context window, focusing on agentic coding, general agents and tool calling, and multimodal perception and reasoning. The blog provides comparison tables against Claude Opus 4.5, Kimi-K2.5, GLM5, and other models, citing scores such as SWE-bench Verified 78.8, Terminal-Bench 2.0 61.6, and GPQA 90.4, with notes on scaffolds and sampling parameters. A new preserve_thinking API option retains historical thinking across multi-turn tasks, which the company reports improves decision consistency in agentic tasks and may reduce token consumption; demos cover frontend web development, OpenClaw/Qwen Code/Claude Code integration, visual grounding, generating frontend code from UI screenshots, and video understanding.

## Practical use

Developers can learn the model's positioning, benchmark setup details, and API usage, including sample code compatible with OpenAI and Anthropic protocols, plus how to configure access in third-party coding assistants like OpenClaw, Claude Code, and Qwen Code. The preserve_thinking parameter documentation helps guide parameter choices for multi-step agent tasks.

## Evidence and limitations

The reported scores are official self-reported results, with some benchmarks using internal scaffolds, internal benchmarks (QwenClawBench, QwenWebBench), or self-corrected public datasets (SWE-bench Pro), limiting comparability with third-party results. The demos are officially curated examples, and real-world performance needs independent verification.

[Source](https://qwen.ai/blog?id=qwen3.6)
