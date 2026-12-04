---
article_id: c8b1d5b17f8df8c1b76e
source_content_hash: 6d122a5b1a2b4ab9c25380cb5df196403a3a3f5d14302a7063c5a39b0816b233
source_summary_hash: f8db3d3b46b0929e6d2afeb5b3ade69641c001d9193db013b29c1db7aa91118d
generated_at: '2026-12-04T12:16:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Both models have a 1M token context window by default
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:56+00:00'
  input_hash: 3b9e38916ec0608f273da5641fb2ad1d58e21f4805c80fe699e11a2922591f9c
---

# Claude Fable 5.1 and Claude Mythos 5.1 release notes

Claude Fable 5.1 succeeded Fable 5 for long-running agentic coding, knowledge work, and research, while Claude Mythos 5.1 shipped alongside it for Project Glasswing participants. Both models had a default 1M-token context window, 128K maximum output tokens, and always-on adaptive thinking. Pricing was $10/$50 per million tokens, unchanged from Fable 5, with cache reads reduced to $0.25 per million tokens. Fable 5.1 was available on the Claude API, Amazon Bedrock, Google Cloud, and Microsoft Foundry. `tool_choice` values `any` and `tool` returned a 400 error, requiring strict tool use or structured outputs instead; thinking blocks could be returned only to their originating model or a newer one.

## Practical use

The details support migration planning, context and output capacity assessment, API cost estimation, and avoidance of incompatible tool-choice and thinking-block requests.

## Evidence and limitations

No benchmarks or evidence of quality improvements are supplied. Mythos 5.1 was restricted to project participants, and pricing and platform availability reflect the announcement's time.

[Source](https://claude.com/changelog/claude-fable-5-1-and-mythos-5-1)
