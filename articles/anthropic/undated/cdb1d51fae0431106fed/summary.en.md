---
article_id: cdb1d51fae0431106fed
source_content_hash: 853fd1531a467b301494981b04c27340dfc295284af7ff571b94cd1ddf43d8e2
source_summary_hash: 74501a0763b73675cdc047b02d9f9ad19f9725434279fe41241278a0a51d1c98
generated_at: '2026-11-13T10:55:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Haiku 5.5 is designed for high-volume, cost-sensitive tasks.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:14+00:00'
  input_hash: a40893a14349e1a9377c569102c1585e20febc4aa3ce9a61877d64a3d9af35e2
---

# Claude Haiku 5.5

The article introduces Claude Haiku 5.5, a small model aimed at high-frequency, cost-sensitive tasks such as summarization, context compression, database queries, classification, and coding subagents, and the first Haiku with an adjustable reasoning effort setting. Anthropic reports improvements over Haiku 4.5 on multiple benchmarks and alignment evaluations, and estimates roughly 75% lower average running cost based on historical request distributions and tokenization changes. The announcement also covers a Sonnet 5.5 cache-read price cut, API credits for subscribers, and SDK updates.

## Practical use

Useful for splitting agent workflows, choosing a low-cost model for subtasks, and estimating migration costs; it also clarifies that complex agentic coding is still better suited to larger models.

## Evidence and limitations

Results are official model evaluations without full methodology or customer testing details, and the 75% figure is an estimate based on a specific request distribution. 'Fastest' refers to standard speed only (footnotes note it is slower than Opus in Fast Mode), and pricing and availability reflect the time of the announcement.

[Source](https://www.anthropic.com/claude-haiku-5-5)
