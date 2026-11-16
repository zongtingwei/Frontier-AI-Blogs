# Qwen3.6-35B-A3B: Agentic Coding Power, Now Open to All

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-15

The blog covers the open-source release of Qwen3.6-35B-A3B, a sparse MoE model with 35B total parameters and only 3B activated per token. Official evaluations report 73.4 on SWE-bench Verified and 51.5 on Terminal-Bench 2.0, exceeding the prior Qwen3.5-35B-A3B and approaching the dense Qwen3.5-27B, with vision-language benchmarks mostly comparable to Claude Sonnet 4.5 and a RefCOCO score of 92.0. The model supports thinking and non-thinking modes and is available via Qwen Studio, the Alibaba Cloud Model Studio API (qwen3.6-flash), or Hugging Face and ModelScope weights, and works with coding assistants including OpenClaw, Qwen Code, and Claude Code.

## Practical use

Useful for learning the open-source model's size, benchmark scores, and access options; the post includes OpenAI- and Anthropic-compatible API example code plus configuration steps for OpenClaw, Qwen Code, and Claude Code, directly applicable to self-hosting or terminal agent coding setups.

## Evidence and limitations

Performance figures are officially self-reported, partly using internal benchmarks (e.g., QwenClawBench, QwenWebBench) with self-chosen evaluation frameworks and judge models, and some SWE-bench Pro tasks were revised, so results may not match third-party reproduction; evaluations compare model capability and do not reflect real-project outcomes.

[Source](https://qwen.ai/blog?id=qwen3.6-35b-a3b)
