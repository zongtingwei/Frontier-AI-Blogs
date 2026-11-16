---
article_id: f9c84082a72b7c00eb6b
source_content_hash: 824dd19a0e32876a01c97faa3a5d895da84ecc37110cb563539975bc8e34a749
source_summary_hash: b8a0b350f61a479fed33724c302eb6a262abaa032d8c3b3c0cf221c8de3f33b1
generated_at: '2026-11-16T12:47:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GSPO defines the importance ratio based on sequence likelihood and
  performs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:08+00:00'
  input_hash: e3db3ee0cd9535fb74c688e26b5c8c732e83801ea431f563dcc7463d498ff139
---

# GSPO: Sequence-Level RL Algorithm for Scalable LLM Training

The blog proposes Group Sequence Policy Optimization (GSPO), which defines the importance ratio based on sequence likelihood with sequence-level clipping and optimization. Experiments on a cold-start model fine-tuned from Qwen3-30B-A3B-Base show higher training efficiency than GRPO on AIME'24, LiveCodeBench and CodeForces at the same cost, with improvements that scale with training compute. GSPO also removes the Routing Replay dependency for MoE RL and is more tolerant of precision discrepancies.

## Practical use

Offers a sequence-level solution to GRPO's instability and MoE expert-activation volatility, applicable to improving RL training stability and simplifying infrastructure (e.g., directly using inference-engine likelihoods).

## Evidence and limitations

Results are self-reported from a single 30B-scale MoE cold-start model; applicability to other scales and model types needs independent verification; paper is arXiv:2507.18071.

[Source](https://qwenlm.github.io/blog/gspo)
