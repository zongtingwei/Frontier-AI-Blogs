---
article_id: acbf1811116c02b7b38c
source_content_hash: 0dbc6b2eb1e5dc201816ecd8ab419d464f47e5d3c023d9816f41d012099f5f8b
source_summary_hash: 600728dd451eb81c7b74e750e25c1f99fac26a589a8593b529e2b0d303967815
generated_at: '2026-12-13T12:40:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: they turn into opportunities more than twice as often as leads from
  the old form, and close about five days faster
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:59+00:00'
  input_hash: 50e500a252e78b35410d6f371d5eac6158eaba762fc9a62878b155ab7a46cc52
---

# How Anthropic's Sales Team Rebuilt Inbound with Claude Managed Agents

Anthropic sales development lead Carl Johnson describes a buying agent built on Claude Managed Agents (beta), deployed on the Contact Sales and Pricing pages and in-product to answer questions about pricing, seats, and security/compliance and guide customers toward purchase. The agent handles thousands of conversations daily; leads it escalates to sales convert to opportunities more than twice as often as leads from the old form and close about five days faster, and one rep saw email exchanges per deal drop from roughly 10 to 6 with about 2.5x more closed-won output. Lessons include giving the agent goals rather than rule lists, keeping prompts concise, involving domain experts in iteration, and using human-handoff reasons as feedback (the share of conversations needing human intervention fell by roughly half).

## Practical use

Offers concrete practices for quickly building a sales-scenario agent with Claude Managed Agents (one engineer launched it in weeks, sales staff edit prompts directly in the Console, versioning enables rollback) plus prompt-design and development lessons, useful as a reference for companies building their own support or buying agents.

## Evidence and limitations

Results are Anthropic's self-reported internal sales figures without third-party verification; the agent is opt-in and built around Anthropic's own product and sales process, limiting transferability. Managed Agents is a beta product, and features and results described at publication may not reflect its current state.

[Source](https://claude.com/resources/articles/how-anthropics-sales-team-rebuilt-inbound-with-claude-managed-agents)
