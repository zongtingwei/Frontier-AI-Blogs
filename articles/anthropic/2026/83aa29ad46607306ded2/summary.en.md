---
article_id: 83aa29ad46607306ded2
source_content_hash: 3735b172378b3c573ecdd7271317fe1e33f294fca0660354ee22ce4f919a69ee
source_summary_hash: abbf7eceeafa961cbc2d21bfe55fae5eea8bf678973367f30014354e304a1491
generated_at: '2026-12-04T12:16:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: performs at the level of Claude Fable 5.1 on most work and costs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:33+00:00'
  input_hash: 2c3ba6f644c6b7194ac4e069b4b28a6ed4327a009f8ea2621e6e12c17bf6c3f4
---

# Claude Opus 5.5 Announced

Claude Opus 5.5, the first model in the Claude 5.5 family, performed at the level of Claude Fable 5.1 on most work, cost about 40% less to run than Opus 5 on typical workloads, and generated output more than 30% faster. Input and output cost $4 and $20 per million tokens, 20% less than Opus 5, while cache reads fell 60% to $0.20. It had a default 1M-token context window, 128K maximum output tokens, and always-on adaptive thinking, and was available on the Claude API, Amazon Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry.

## Practical use

Five-hour usage limits increased on Pro, Max, Team, and seat-based Enterprise plans. Fast mode, in research preview, ran up to 2.5 times faster in Claude Code and on the Claude Platform at $8 per million input tokens and $40 per million output tokens.

## Evidence and limitations

Thinking could not be disabled: users had to omit the `thinking` field and set depth with effort. `tool_choice` types `any` and `tool` returned a 400 error, so `auto` with strict tool use was required. Computer use on the Claude API and Google Cloud required the `computer_toolset_20260801` toolset, and Claude Code Pro and Team Standard plans defaulted to Opus.

[Source](https://claude.com/changelog/claude-opus-5-5)
