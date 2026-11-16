---
article_id: 45b66faad922efd28827
source_content_hash: 0e2fdfa4d651e1f1de7d2c3aaac4bfb460bcf313963a147e85e6803aebfff216
source_summary_hash: 7356b3463edb957699f58a6dbc9d47bea46140309651071689dd78fcd66a9762
generated_at: '2026-11-16T12:47:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a 480B-parameter Mixture-of-Experts model with 35B active parameters
  which supports the context length of 256K
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:10+00:00'
  input_hash: 17927a51074982e2e81e11033f893ab32bb3e82d022eadbf5898ff8f9e530348
---

# Qwen3-Coder: 480B-A35B Agentic Coding Model Released

The blog announces Qwen3-Coder, with flagship Qwen3-Coder-480B-A35B-Instruct, a 480B-parameter MoE model with 35B active parameters, natively supporting 256K context (up to 1M with YaRN). Pre-training used 7.5T tokens (70% code), and post-training introduced long-horizon Agent RL with a system running 20,000 parallel environments; official results claim open-source state-of-the-art on SWE-Bench Verified without test-time scaling, with agentic capabilities comparable to Claude Sonnet 4. The Qwen Code CLI is also open-sourced, with setup guides for Claude Code, Cline and the DashScope API.

## Practical use

Provides concrete configuration steps for integrating Qwen3-Coder with Qwen Code, Claude Code, Cline and OpenAI-compatible APIs, useful for building agentic coding workflows; the Agent RL environment-scaling approach serves as a training-method reference.

## Evidence and limitations

SWE-Bench and other performance numbers are officially self-reported; the Claude Sonnet 4 comparison lacks full evaluation details; Qwen Code is a research-purpose fork of Gemini CLI.

[Source](https://qwenlm.github.io/blog/qwen3-coder)
