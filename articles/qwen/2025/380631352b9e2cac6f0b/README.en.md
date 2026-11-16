# Qwen3 Release: Hybrid Thinking Modes and 119-Language Support

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-29

The blog releases the Qwen3 series; flagship Qwen3-235B-A22B (235B total, 22B active parameters) is officially claimed to be competitive with DeepSeek-R1, o1, o3-mini, Grok-3 and Gemini-2.5-Pro on coding and math benchmarks. Two MoE models and six dense models (0.6B to 32B) are open-weighted under Apache 2.0. Key features include hybrid thinking/non-thinking modes with thinking-budget control, support for 119 languages and dialects, and improved MCP and tool-calling. Pre-training used ~36 trillion tokens in three stages; post-training used four stages: long-CoT cold start, reasoning RL, mode fusion, and general RL.

## Practical use

Provides concrete code and configurations for deploying Qwen3 with transformers, SGLang, vLLM, Ollama and more; the /think and /no_think soft switches and Qwen-Agent examples can be used directly for tool-calling applications; the pre- and post-training pipelines serve as training-method references.

## Evidence and limitations

Comparisons with closed-source models are officially self-reported benchmarks; actual performance varies by task and requires independent verification; the depth of 119-language support is not detailed per language.

[Source](https://qwenlm.github.io/blog/qwen3)
