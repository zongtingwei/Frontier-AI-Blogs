---
article_id: 751ffa9fc6719d45aaa8
source_content_hash: e5672202cc4697793331d4893d9d3f57c7040a691bfeced0a2a28cc2cbce49a1
source_summary_hash: f612c2c0df8367d2a8818e1a897c8d95a57108c9e41674348c6310bd8b72d15a
generated_at: '2026-11-13T10:56:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: They built Sidekick, an AI-enabled commerce assistant, to make it easier
  for merchants
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:17+00:00'
  input_hash: a4f4ad2e1042360654978b03c67ef60317826a72275a553cb65f72e722cb313b
---

# How Shopify Uses Anthropic's Claude on Google Cloud to Supercharge Sidekick

Shopify enhances its merchant assistant Sidekick using Claude on Google Cloud, translating natural language into ShopifyQL queries and combining product, analytics, and business context through multi-step tool calls. At the time, Sidekick used Claude Sonnet 4.5; the case highlights the balance of reasoning quality, response latency, and service availability, and claims that new merchants' time to first sale can shrink from weeks to days. The article also describes Shopify employees using Claude Code to build internal tools, including letting non-frontend developers create interfaces and workflows.

## Practical use

Provides an implementation reference for a commerce assistant: combining natural-language queries, business context, and serial/parallel tool calls while managing cumulative latency across calls, plus an example of extending internal tool development to non-specialist developers.

## Evidence and limitations

The time-to-first-sale, sub-second response, and development speedup figures are case-study claims without disclosed samples, controls, or measurement methods, so general benefits or causation cannot be inferred. Descriptions of around-the-clock availability and coverage scale do not constitute independently verified service guarantees.

[Source](https://claude.com/customers/shopify)
