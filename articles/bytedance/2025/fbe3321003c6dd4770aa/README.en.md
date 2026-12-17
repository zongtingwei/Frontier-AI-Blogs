# Data, Reinforcement Learning, and Training Systems for the Seed-Thinking-v1.5 Reasoning Model

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-14

Seed-Thinking-v1.5 is an MoE reasoning model with 200B total parameters and 20B activated parameters, using verifiable and non-verifiable data, a dual-track reward system, and two-stage SFT and RL training. The team also presents HybridFlow, a streaming reasoning system, a three-layer parallel architecture, and BeyondAIME for differentiating performance on very difficult mathematics. Official figures include 86.7 on AIME 2024, 55.0% Codeforces pass@8, and 77.3% on GPQA, with claimed human-evaluation performance 8% above DeepSeek R1 and 50% lower unit reasoning cost.

## Practical use

The article is a reference for verifiable-data cleaning, preference training on non-verifiable tasks, long-chain-of-thought SFT, RL stability, and distributed MoE training-system design.

## Evidence and limitations

The metrics, cost claims, threefold training speedup, and validator training/test accuracy above 99% are team-reported and lack standardized third-party reproduction. API testing was planned to begin on April 17 and BeyondAIME was to be released, so neither should be treated as permanently available.

[Source](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)
