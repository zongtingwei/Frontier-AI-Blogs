# Qwen3.6-27B: Flagship-Level Coding in a 27B Dense Model

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

Qwen3.6-27B is a 27B-parameter open-source dense multimodal model supporting thinking and non-thinking modes and processing images and video. Vendor-reported benchmarks show it surpassing the previous-generation open-source flagship Qwen3.5-397B-A17B (397B total/17B activated MoE) on major agentic coding benchmarks: SWE-bench Verified 77.2 vs 76.2, Terminal-Bench 2.0 59.3 vs 52.5, SkillsBench 48.2 vs 30.0, plus GPQA Diamond at 87.8. Weights are available on Hugging Face and ModelScope, compatible with OpenClaw, Qwen Code, and Claude Code, with the Alibaba Cloud Model Studio API said to be coming soon.

## Practical use

Lets developers self-host a high-performing coding model at a widely deployable 27B dense scale; benchmark tables allow comparison against dense and MoE baselines and closed models such as Claude 4.5 Opus, and configuration examples ease integration with third-party coding assistants.

## Evidence and limitations

Performance figures are officially self-reported, with some benchmarks using internal scaffolding or corrected private test sets (e.g., SWE-bench Pro evaluated after correcting tasks), so results may not be directly comparable to public leaderboards; some vision benchmarks lack baseline scores; API availability depends on subsequent official releases.

[Source](https://qwen.ai/blog?id=qwen3.6-27b)
