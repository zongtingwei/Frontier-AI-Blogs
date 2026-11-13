# How Shopify Uses Anthropic's Claude on Google Cloud to Supercharge Sidekick

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Shopify enhances its merchant assistant Sidekick using Claude on Google Cloud, translating natural language into ShopifyQL queries and combining product, analytics, and business context through multi-step tool calls. At the time, Sidekick used Claude Sonnet 4.5; the case highlights the balance of reasoning quality, response latency, and service availability, and claims that new merchants' time to first sale can shrink from weeks to days. The article also describes Shopify employees using Claude Code to build internal tools, including letting non-frontend developers create interfaces and workflows.

## Practical use

Provides an implementation reference for a commerce assistant: combining natural-language queries, business context, and serial/parallel tool calls while managing cumulative latency across calls, plus an example of extending internal tool development to non-specialist developers.

## Evidence and limitations

The time-to-first-sale, sub-second response, and development speedup figures are case-study claims without disclosed samples, controls, or measurement methods, so general benefits or causation cannot be inferred. Descriptions of around-the-clock availability and coverage scale do not constitute independently verified service guarantees.

[Source](https://claude.com/customers/shopify)
