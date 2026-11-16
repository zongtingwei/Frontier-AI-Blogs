# Qwen3-Coder: 480B-A35B Agentic Coding Model Released

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-22

The blog announces Qwen3-Coder, with flagship Qwen3-Coder-480B-A35B-Instruct, a 480B-parameter MoE model with 35B active parameters, natively supporting 256K context (up to 1M with YaRN). Pre-training used 7.5T tokens (70% code), and post-training introduced long-horizon Agent RL with a system running 20,000 parallel environments; official results claim open-source state-of-the-art on SWE-Bench Verified without test-time scaling, with agentic capabilities comparable to Claude Sonnet 4. The Qwen Code CLI is also open-sourced, with setup guides for Claude Code, Cline and the DashScope API.

## Practical use

Provides concrete configuration steps for integrating Qwen3-Coder with Qwen Code, Claude Code, Cline and OpenAI-compatible APIs, useful for building agentic coding workflows; the Agent RL environment-scaling approach serves as a training-method reference.

## Evidence and limitations

SWE-Bench and other performance numbers are officially self-reported; the Claude Sonnet 4 comparison lacks full evaluation details; Qwen Code is a research-purpose fork of Gemini CLI.

[Source](https://qwenlm.github.io/blog/qwen3-coder)
