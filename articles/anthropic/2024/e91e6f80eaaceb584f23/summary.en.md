---
article_id: e91e6f80eaaceb584f23
source_content_hash: 77900f5c14a829f99c9ed307b0db9a68cc835a5818e3d0160509082c292c1bad
source_summary_hash: 82fd0cb73c4fe446a2744d67610934f1f2477495213948fafa7f77767e01e6b5
generated_at: '2026-12-14T12:42:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: solved 64% of problems, outperforming Claude 3 Opus which solved 38
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:11+00:00'
  input_hash: 82427979c620926da76bca3d4120b423e64d2a30ebee91579ef4a853a2feb46f
---

# Claude 3.5 Sonnet

The blog announces Claude 3.5 Sonnet, claiming it outperforms competitors and Claude 3 Opus on benchmarks including GPQA, MMLU, and HumanEval, with twice the speed of Opus, pricing of $3 per million input tokens and $15 per million output tokens, and a 200K-token context window. In Anthropic's internal agentic coding evaluation, the model solved 64% of problems, versus 38% for Claude 3 Opus. The post also covers improved vision capabilities, the Artifacts preview feature on Claude.ai, and safety assessments (red teaming maintained at ASL-2, with pre-deployment testing by the UK AISI).

## Practical use

It documents the model's benchmark performance, pricing, and availability channels (Claude.ai, API, Amazon Bedrock, Google Cloud Vertex AI) at the time, plus the design rationale for Artifacts, useful for comparing historical model capabilities and choosing use cases.

## Evidence and limitations

Performance figures come from Anthropic's self-reported and internal evaluations, which do not equal real-world task results; Artifacts was a preview feature at the time, and stated future plans (3.5 Haiku/Opus, Memory, etc.) reflect announcements then, not current status.

[Source](https://www.anthropic.com/news/claude-3-5-sonnet)
