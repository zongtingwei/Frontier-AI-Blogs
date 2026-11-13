---
article_id: 6f42239c080ae4968575
source_content_hash: d14c080f5146cfb3f7f96578d232ce3c4e712e8543c73ac5f8039735c233a437
source_summary_hash: 6775b7f5339c3d2ce6cb6299709b3c75932dfe72034fa8fe06871afefbfaca85
generated_at: '2026-11-13T10:42:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A judge, which runs on Haiku, reads every communication before it’s
  sent.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 27a51f84ec5569014788d7e31ebdb8a527ee0ec417dbba68465f23bd44f24720
---

# How Curative is building a national provider network with agents on Claude

The article describes how Curative built Gwen, a contracting agent on Claude, to handle provider outreach, rate negotiation, and contract amendments, with other agents reviewing quotes and outgoing messages and non-standard items routed to human approval. The company reports about 23,000 contracts signed through Gwen, adding 2,000 to 2,400 per week, compared with 2,100 for all of 2025. Its lessons include isolating single tasks per run, adapting to the fax channel, keeping audit logs, and piloting first in scenarios that do not involve protected health information.

## Practical use

It is a reference for designing agents for long-cycle business processes, especially independent review, gradual delegation, communication checks, and improving the system based on historical run records.

## Evidence and limitations

Contract counts, efficiency, and dispute response times are all company self-reported, with no independent audit or controlled study. Faster replies do not mean disputes are resolved, and no improvements in care quality, patient outcomes, or overall costs are demonstrated.

[Source](https://claude.com/resources/articles/how-curative-is-building-a-national-provider-network-with-agents-on-claude)
