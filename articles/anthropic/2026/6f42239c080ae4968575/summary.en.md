---
article_id: 6f42239c080ae4968575
source_content_hash: 747a63a0f3c3bce5c786196276fd36fbe7dca9873e303545c81bfe69d0151d3c
source_summary_hash: 4331b09b59983e70ab534bdc8304409aa41ef6b92e751529f9887487465fa919
generated_at: '2026-12-17T05:41:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Curative built a hierarchy of agents on Claude to sign provider contracts
  about 50 times faster
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:39+00:00'
  input_hash: 75236714b4e76b526ff8c6ed221387ffa155055895b388cd2d74997d23af6db5
---

# How Curative is building a national provider network with agents on Claude

Curative (founded 2020, health plan launched 2022) built a hierarchy of Claude-based agents centered on Gwen, a negotiating agent that signs provider contracts. Gwen mainly runs on Claude Opus, assisted by a Sonnet rate reviewer and a Haiku output checker, with non-standard rates escalated to human approval. The company reports Gwen signs 2,000–2,400 contracts weekly (23,000+ cumulative), roughly 50x faster than its 2025 human team, using about 20 million tokens per contract; signing can take as little as an hour, and claims-dispute responses dropped from about 90 days to under 30 minutes.

## Practical use

Shows a deployed architecture for agent-human collaboration in commercial contract negotiation: a single generic tool (Python), communicating via the counterparty's preferred channel (fax doubled success rates), isolated runs, experimentation outside the PHI environment, sampling historical runs with Claude Code for continuous improvement, and risk control via reviewer agents rather than simply granting the main agent more permissions.

## Evidence and limitations

All figures (50x speed, 23,000 contracts, 2.5x human efficiency) are company-reported or internal estimates, not independently verified. Gwen ran from March to October 2026 as a stage result; the post lacks compliance details for PHI handling (only backend controls and audit logs are mentioned), and its data and future plans (e.g., a care navigation agent) reflect official statements, not current product status.

[Source](https://claude.com/resources/articles/how-curative-is-building-a-national-provider-network-with-agents-on-claude)
