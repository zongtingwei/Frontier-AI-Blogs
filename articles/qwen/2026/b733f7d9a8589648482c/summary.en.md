---
article_id: b733f7d9a8589648482c
source_content_hash: dfe66133e8ec0659a856489d7328e1df53bbd7a7d5c3c28a6ef42da3efa0a44f
source_summary_hash: 928aab7a73bfcc70a21f9a1bf26ab6a21d8327abd5a519fc7fe09d7afc2081a3
generated_at: '2026-11-16T08:45:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: perceives the world with greater accuracy and sharper multimodal reasoning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:43+00:00'
  input_hash: 8c446ca7e13b75b51e29d8093979d4b182410abc6d7c1ad14511f10f41d00eef
---

# Qwen3.6-Plus: Towards Real World Agents

Qwen3.6-Plus is now available via Alibaba Cloud Model Studio API with a default 1M context window, focusing on agentic coding, general agents and tool calling, and multimodal perception and reasoning. The blog provides comparison tables against Claude Opus 4.5, Kimi-K2.5, GLM5, and other models, citing scores such as SWE-bench Verified 78.8, Terminal-Bench 2.0 61.6, and GPQA 90.4, with notes on scaffolds and sampling parameters. A new preserve_thinking API option retains historical thinking across multi-turn tasks, which the company reports improves decision consistency in agentic tasks and may reduce token consumption; demos cover frontend web development, OpenClaw/Qwen Code/Claude Code integration, visual grounding, generating frontend code from UI screenshots, and video understanding.

## Practical use

Developers can learn the model's positioning, benchmark setup details, and API usage, including sample code compatible with OpenAI and Anthropic protocols, plus how to configure access in third-party coding assistants like OpenClaw, Claude Code, and Qwen Code. The preserve_thinking parameter documentation helps guide parameter choices for multi-step agent tasks.

## Evidence and limitations

The reported scores are official self-reported results, with some benchmarks using internal scaffolds, internal benchmarks (QwenClawBench, QwenWebBench), or self-corrected public datasets (SWE-bench Pro), limiting comparability with third-party results. The demos are officially curated examples, and real-world performance needs independent verification.

[Source](https://qwen.ai/blog?id=qwen3.6)
