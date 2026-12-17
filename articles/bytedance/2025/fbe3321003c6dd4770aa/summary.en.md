---
article_id: fbe3321003c6dd4770aa
source_content_hash: f8e5306252d998da8f83098aeb390b5e13a8bdd8378347d28b571d146b02dd20
source_summary_hash: e06b5b05500b0c77ff3722a93372ed42f3902ef829d854649d5cb4ecb1917284
generated_at: '2026-12-17T05:37:32+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The model adopts the MoE architecture, with a total parameter of 200B
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:32+00:00'
  input_hash: cef5e7387c44c5dfc07de966328cfcd628b2588889dc9a6232a81ecd7da31c89
---

# Data, Reinforcement Learning, and Training Systems for the Seed-Thinking-v1.5 Reasoning Model

Seed-Thinking-v1.5 is an MoE reasoning model with 200B total parameters and 20B activated parameters, using verifiable and non-verifiable data, a dual-track reward system, and two-stage SFT and RL training. The team also presents HybridFlow, a streaming reasoning system, a three-layer parallel architecture, and BeyondAIME for differentiating performance on very difficult mathematics. Official figures include 86.7 on AIME 2024, 55.0% Codeforces pass@8, and 77.3% on GPQA, with claimed human-evaluation performance 8% above DeepSeek R1 and 50% lower unit reasoning cost.

## Practical use

The article is a reference for verifiable-data cleaning, preference training on non-verifiable tasks, long-chain-of-thought SFT, RL stability, and distributed MoE training-system design.

## Evidence and limitations

The metrics, cost claims, threefold training speedup, and validator training/test accuracy above 99% are team-reported and lack standardized third-party reproduction. API testing was planned to begin on April 17 and BeyondAIME was to be released, so neither should be treated as permanently available.

[Source](https://seed.bytedance.com/en/blog/bytedance-s-latest-thinking-model-seed-thinking-v1-5-technical-details-disclosed)
