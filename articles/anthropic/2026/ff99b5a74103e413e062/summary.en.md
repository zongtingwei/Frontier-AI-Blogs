---
article_id: ff99b5a74103e413e062
source_content_hash: 97c82535a6894508ded8b46cd68634fab05284b40f92aa72f33d8d41a049d932
source_summary_hash: fe31e483763d8840984b5a943e33dd2c906e09a6b0f5d65d66e065ee8d4021d1
generated_at: '2026-12-23T01:40:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: that brings these proofs closer to real-world use
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:47+00:00'
  input_hash: c0fb6d122575819e478cf10a4003680004ba3b65df3f336be1111677d4603b90
---

# Progress on FlashProve: New features and improved efficiency

Anthropic released an updated version of FlashProve, its open-source research prototype for inference attestation, which proves that a reply is consistent with a pre-committed model without revealing the weights. The new version adds architecture hiding (publishing only one architecture class via the FlashCard DSL) and safety-guard proofs, raises proof throughput up to 30x over the previous version (up to 3,680 tokens/second per H100 for 1k-token requests), supports contexts up to 256k tokens, and includes a research proof of concept for bf16 weight commitments. The protocol relies only on BLAKE2b hashes in the random oracle model, and core properties are formally verified in Lean.

## Practical use

It explains the technical approach and performance data for zero-knowledge provable inference, useful for assessing the feasibility and cost of provider-side verifiable inference, limiting data leakage, detecting model substitution, and proving that safety guards ran.

## Evidence and limitations

It remains a research prototype without independent security auditing. Proofs only indicate the reply is close to the committed model rather than token-for-token identical, leaving room for subtle manipulation; 4-bit quantized models passed verification in English tests. GPU-code hiding is only tested, not Lean-proved; replies and timing may still identify the model, and Fiat–Shamir security conditions remain an open research question.

[Source](https://www.anthropic.com/research/progress-on-flashprove)
