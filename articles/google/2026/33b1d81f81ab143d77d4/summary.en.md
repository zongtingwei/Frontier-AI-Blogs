---
article_id: 33b1d81f81ab143d77d4
source_content_hash: bd55d115da4b6897ddc36e1df7776817dc66504ad1d1cafb0089c7ac1a726061
source_summary_hash: 489217d702894dde5f6079ff1f491f1def694a9578efae2c3600af371c2781e8
generated_at: '2026-11-16T11:21:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: If your traffic exceeds your Priority limits, overflow requests are
  automatically served at the Standard tier
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:35+00:00'
  input_hash: b07981577c76116badc48e8f9f7c6043129ac09830d710b53eadb1c75ce1a1e3
---

# Gemini API introduces Flex and Priority inference tiers

The blog introduced Flex and Priority tiers using unified synchronous endpoints: Flex targeted latency-tolerant background tasks at 50% below Standard pricing in exchange for lower reliability and higher latency, while Priority offered higher request criticality and reliability at a premium. Traffic exceeding Priority limits automatically fell back to Standard, with responses identifying the tier that actually served the request. The article stated that Flex would cover all paid tiers and Priority would be limited to Tier 2/3 paid projects, with both supporting GenerateContent and Interactions API requests.

## Practical use

The routing approach offers a reference for assigning background summarization or data enrichment and real-time interactive requests to different tiers, then checking service and billing against the tier reported in each response.

## Evidence and limitations

Flex's discount involved explicit reliability and latency tradeoffs. The source did not specify Priority's premium, latency metrics or availability guarantees, and fallback did not mean retaining Priority service quality.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-flex-and-priority-inference)
