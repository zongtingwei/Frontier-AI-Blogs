---
article_id: 068eb427302c0a7c73a9
source_content_hash: 16a9fdda258be580b43139be560a339c34f09c96f303be06e9616c59fb281bc3
source_summary_hash: ff6b97b32c794173f0697399a12dd28fc8a1301ceb5efe4bc9e66c1db83875a7
generated_at: '2026-11-16T08:45:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: improved agentic coding capability over Qwen3.6-Plus
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:44+00:00'
  input_hash: 4e730c5a123938a7a76c0b21fd4931f88e5eb332285b15b446927514c07d5508
---

# Qwen3.6-Max-Preview: Smarter, Sharper, Still Evolving

The Qwen team released Qwen3.6-Max-Preview, an early preview of its next proprietary model after Qwen3.6-Plus, available via the Alibaba Cloud Model Studio API (model name qwen3.6-max-preview) and Qwen Studio. The company reports gains over Qwen3.6-Plus on agentic coding benchmarks (SkillsBench +9.9, SciCode +6.3, NL2Repo +5.0, Terminal-Bench 2.0 +3.8), knowledge benchmarks (SuperGPQA +2.3, QwenChineseBench +5.3), and instruction following (ToolcallFormatIFBench +2.8), and claims the highest scores across six coding benchmarks: SWE-bench Pro, Terminal-Bench 2.0, SkillsBench, QwenClawBench, QwenWebBench, and SciCode. The API supports a preserve_thinking feature that retains thinking content from prior turns, recommended for agentic tasks, with interfaces compatible with both OpenAI and Anthropic specifications.

## Practical use

Developers can learn how this preview differs from Qwen3.6-Plus in capabilities and use cases (agentic coding, multi-turn agentic tasks), and test it directly using the example code from the blog via the OpenAI-compatible API or Qwen Studio.

## Evidence and limitations

All scores are vendor-reported with no third-party verification. The model is an early preview still being iterated on, later versions may change, and the API was labeled coming soon, so availability depends on official announcements.

[Source](https://qwen.ai/blog?id=qwen3.6-max-preview)
