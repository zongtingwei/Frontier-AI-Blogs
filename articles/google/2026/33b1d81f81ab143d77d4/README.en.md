# Gemini API introduces Flex and Priority inference tiers

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-02

The blog introduced Flex and Priority tiers using unified synchronous endpoints: Flex targeted latency-tolerant background tasks at 50% below Standard pricing in exchange for lower reliability and higher latency, while Priority offered higher request criticality and reliability at a premium. Traffic exceeding Priority limits automatically fell back to Standard, with responses identifying the tier that actually served the request. The article stated that Flex would cover all paid tiers and Priority would be limited to Tier 2/3 paid projects, with both supporting GenerateContent and Interactions API requests.

## Practical use

The routing approach offers a reference for assigning background summarization or data enrichment and real-time interactive requests to different tiers, then checking service and billing against the tier reported in each response.

## Evidence and limitations

Flex's discount involved explicit reliability and latency tradeoffs. The source did not specify Priority's premium, latency metrics or availability guarantees, and fallback did not mean retaining Priority service quality.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-flex-and-priority-inference)
