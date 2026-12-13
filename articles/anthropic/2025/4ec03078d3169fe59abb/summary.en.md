---
article_id: 4ec03078d3169fe59abb
source_content_hash: b786d33a62e48783e9ff05644b3e6977e0b03e13c4d6600c085c1b47143a8eee
source_summary_hash: 1d2e3b3ed11c3a981cadd60b667926028c98e61a199b1182630c6b0d81b2fb4f
generated_at: '2026-12-13T12:42:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: leading on SWE-bench (72.5%) and Terminal-bench (43.2%)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:07+00:00'
  input_hash: b31cb4fc58d5e274ae4c98d524b38ea88d2b7b78e160ca00ca87faba31ad5310
---

# Introducing Claude 4

Anthropic released two hybrid reasoning models, Claude Opus 4 and Claude Sonnet 4. The company reports Opus 4 scoring 72.5% on SWE-bench Verified and 43.2% on Terminal-bench, able to work for hours on long tasks, while Sonnet 4 scores 72.7% on SWE-bench with gains over Sonnet 3.7 in coding and instruction following. The release also adds tool use within extended thinking (beta), parallel tool calls, memory files, a general-availability Claude Code (with VS Code/JetBrains extensions, GitHub Actions background tasks, and an SDK), plus four API capabilities: a code execution tool, MCP connector, Files API, and one-hour prompt caching. Pricing is unchanged: Opus 4 at $15/$75 per million input/output tokens, Sonnet 4 at $3/$15.

## Practical use

Provides the official benchmark scores, pricing, and availability channels (Claude, API, Amazon Bedrock, Vertex AI), plus concrete use cases for extended thinking, memory files, and the Claude Code SDK; the appendix's TAU-bench and SWE-bench methodology notes help interpret the benchmark numbers.

## Evidence and limitations

Benchmark scores are company-reported: TAU-bench used policy-attached prompts, and the high-compute SWE-bench scores (79.4%/80.2%) used parallel sampling with an internal scoring model for selection. Customer testimonials (Cursor, Replit, Block, etc.) are self-reported; features and pricing at publication time may not reflect current status.

[Source](https://www.anthropic.com/news/claude-4)
