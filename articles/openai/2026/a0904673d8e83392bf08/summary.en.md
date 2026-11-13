---
article_id: a0904673d8e83392bf08
source_content_hash: b73ce7c4c15b4ce86ec9851980b0f915830877bbcbd4b6de10eee7d6c238b3c6
source_summary_hash: 9e416999d7b083700317fe374ccd2e95441e8bbc4b698b5ac46b20351381e48f
generated_at: '2026-11-13T10:48:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The team built a hybrid architecture that uses OpenAI models for reasoning-intensive
  steps
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: af0abe48c73972a160ff449d8d9972212daebd3e57447f7103306303fb927ad3
---

# Gradient Labs gives every bank customer an AI account manager

Gradient Labs built banking customer-service agents on OpenAI models, using a central reasoning agent, specialized skills, and parallel guardrails to maintain procedural state through identity verification, card freezing, and dispute handling. The company reports GPT-4.1 reached 97% process-trajectory accuracy in one early evaluation versus 88% for another vendor, and was migrating some production traffic to GPT-5.4 mini and nano at the time. Deployment combined replaying real conversations, synthetic edge cases, and gradual small-traffic expansion.

## Practical use

Offers a reference for end-to-end process evaluation, routing by task complexity, and progressive deployment, especially for customer-service systems that must maintain state across steps.

## Evidence and limitations

The accuracy, latency, up-to-98% customer satisfaction, and revenue growth figures are company or customer self-reported without full samples or independent verification in the text. These results do not prove zero hallucination or full compliance.

[Source](https://openai.com/index/gradient-labs)
