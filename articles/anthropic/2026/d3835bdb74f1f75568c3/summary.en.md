---
article_id: d3835bdb74f1f75568c3
source_content_hash: cec59675c8abce415a3144aa2a26e376fc67a68b21a3d3eda633b7055af99963
source_summary_hash: a7892c92e23b2ed198e038258419c03a556c05310d73882ed62a04c786507742
generated_at: '2026-12-04T12:16:41+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the API returns a signed compaction block that summarizes the messages
  you sent
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:41+00:00'
  input_hash: 933c3e75e58702293603f9db8b11ec2f719a6f8c9d216f0bcb93f4178bf9003f
---

# Claude API Adds On-Demand Conversation Compaction

The post announced that applications could decide when to summarize a conversation instead of waiting for a limit. Sending the top-level `compaction` parameter returned a signed compaction block summarizing the submitted messages; later requests could send that block first in place of those messages. The request could run in the background, recent turns could remain verbatim after the summary, and the beta required the `compact-2026-09-04` header on select Claude API models.

## Practical use

It lets applications control long-conversation context on their own schedule while preserving recent turns word for word.

## Evidence and limitations

The beta covered only select models and required a dedicated header; the post provided no summary-quality, cost, or latency measurements.

[Source](https://claude.com/changelog/compaction-on-demand)
