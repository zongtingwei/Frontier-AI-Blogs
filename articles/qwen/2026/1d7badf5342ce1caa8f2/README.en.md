# Pushing Qwen3-Max-Thinking Beyond its Limits

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-26

The Qwen team introduces its flagship reasoning model Qwen3-Max-Thinking, scaled up in parameters and trained with reinforcement learning, matching GPT-5.2-Thinking, Claude-Opus-4.5, and Gemini 3 Pro across 19 benchmarks. Two key enhancements: autonomous tool calling (Search, Memory, Code Interpreter) during conversations, and a multi-turn test-time scaling strategy that condenses key points from prior rounds via a 'take-experience' mechanism for iterative self-reflection, outperforming standard parallel sampling at similar token cost (GPQA 90.3→92.8, LiveCodeBench v6 88.0→91.4, HLE with tools 55.8→58.3). The model is available in Qwen Chat and via API (qwen3-max-2026-01-23), which supports both OpenAI and Anthropic protocols and can be used with Claude Code.

## Practical use

Readers get benchmark scores across capability dimensions and details of the test-time scaling strategy; developers can follow the blog's Python and Claude Code configuration examples to access the model through Alibaba Cloud Model Studio.

## Evidence and limitations

All data are officially self-reported evaluations with special settings on some benchmarks (e.g., HLE used only the text subset with relevant websites blocked; Arena-Hard v2 win rates judged by GPT-4.1), so comparisons with other models may not be fully fair. The post reflects features and availability at publication time and may not represent the current state.

[Source](https://qwen.ai/blog?id=qwen3-max-thinking)
