---
article_id: 9e2aa588be35956736ad
source_content_hash: 1494a927e6e8a91f2bbf8d8e605034a8debdb4352b24a8acace64d7a166e4a9b
source_summary_hash: c46671c22c20b00b5d5c717899930ec55548d04bfd5da7d14c8688d03ce211f8
generated_at: '2026-11-13T10:48:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The team reviews CLUE's dispositions and tracks disagreements, but
  they're still building the feedback loops
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: ba7eee2c206327c8cfa4a0ef43475cf24b9cf211a5598be5e845aee74a9f0723
---

# How Anthropic's cybersecurity team built a threat detection platform with Claude Code

Anthropic's security team used Claude Code to build CLUE, which pulls in context from logs, Slack, internal documents, and code for alert triage and natural-language investigation, orchestrating subagents to run parallel queries and produce auditable summaries. The team reports that false alerts dropped from roughly one-third to 7%, and that over 30 days CLUE executed about 12,000 queries and 27,000 tool calls, estimated to correspond to 1,870 hours of manual work. The article acknowledges that measurement mechanisms for detection accuracy and human-AI complementarity are still being established.

## Practical use

Offers security operations teams design references for connecting internal business context, enriching alerts automatically, preserving investigation trails, and restricting tool and data permissions.

## Evidence and limitations

Results come from Anthropic's internal deployment and the manual-hours figure is an estimate; the full false-positive methodology, missed-detection rate, and independent evaluation are not disclosed, and proactive threat hunting and multi-strategy investigation remain planned or experimental.

[Source](https://claude.com/resources/articles/how-anthropic-uses-claude-cybersecurity)
