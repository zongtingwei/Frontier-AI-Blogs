# GSPO: Sequence-Level RL Algorithm for Scalable LLM Training

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-27

The blog proposes Group Sequence Policy Optimization (GSPO), which defines the importance ratio based on sequence likelihood with sequence-level clipping and optimization. Experiments on a cold-start model fine-tuned from Qwen3-30B-A3B-Base show higher training efficiency than GRPO on AIME'24, LiveCodeBench and CodeForces at the same cost, with improvements that scale with training compute. GSPO also removes the Routing Replay dependency for MoE RL and is more tolerant of precision discrepancies.

## Practical use

Offers a sequence-level solution to GRPO's instability and MoE expert-activation volatility, applicable to improving RL training stability and simplifying infrastructure (e.g., directly using inference-engine likelihoods).

## Evidence and limitations

Results are self-reported from a single 30B-scale MoE cold-start model; applicability to other scales and model types needs independent verification; paper is arXiv:2507.18071.

[Source](https://qwenlm.github.io/blog/gspo)
