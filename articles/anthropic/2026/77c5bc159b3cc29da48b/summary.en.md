---
article_id: 77c5bc159b3cc29da48b
source_content_hash: 97622c644b7a48a2d77984f783e251bd690fed3005352c0ef186de0cf5dcfa56
source_summary_hash: a4a5fc47ec561c1610398d1edc549f9d7740d7b4d394ac784b58b4ca03ad238c
generated_at: '2026-11-13T10:46:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When the agent proactively suggests a change, a person approves it
  before anything goes live
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 59d89702b21ca88e4db3e60804252e59c82acbf827deaac3bcccaf03b4af5920
---

# Building commerce agents with Claude

The article introduces commerce agent blueprints released at the time, including a shopping agent, a merchant agent, and Claude Code plugins, covering retail, travel, telecom, and ticketing scenarios. The shopping agent can search products, compare options, build carts, and handle after-sales issues, with payments handled by merchants' existing flows; the merchant agent analyzes sales, inventory, and promotions, with proactively suggested changes requiring human approval. The blueprints stress grounding products and prices in real catalogs and avoiding manipulative upselling.

## Practical use

Offers a modifiable reference implementation for teams defining shopper-side and merchant-side functionality, system integration points, payment boundaries, and human approval workflows.

## Evidence and limitations

Cart uplift, purchase completion rates, and deployment speed come from official or customer statements, without sample sizes or controlled methodology disclosed. The reference implementations still require integration with each enterprise's own catalogs, policies, and payment systems.

[Source](https://claude.com/resources/articles/claude-for-commerce-agents)
