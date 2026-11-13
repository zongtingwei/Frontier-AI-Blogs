---
article_id: 3c2715ba8c646fe77a57
source_content_hash: 9004aab4595f6c2b623418863a7986a4e63ef9ee8407602e28253f2f3eb578c8
source_summary_hash: 6499be0f5f4705b74d9f314ab69d6fa26814b7022ce3da2853251e2ef202d524
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We train on a distribution over tasks, sharing the sub-policies while
  learning a new master policy
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: def3baf443250c747ce6d43fa786a1723b9bdf7296e35ce54defd04f7ac14b9c
---

# Learning a hierarchy

The article introduces the hierarchical reinforcement learning algorithm meta-learning shared hierarchies (MLSH), where a master policy selects sub-policies at fixed time intervals, converting long-horizon tasks into shorter sequences of high-level actions. During training, sub-policies are shared across tasks while a new master policy is learned for each sampled task, seeking reusable behavioral components that aid fast adaptation to new tasks. In a MuJoCo Ant navigation environment of nine mazes, the algorithm discovers directional walking or crawling skills and reuses them in larger tasks.

## Practical use

It provides a concrete structure for long-horizon control and cross-task skill reuse, with a meta-learning design of shared sub-policies and re-trained master policies to reference.

## Evidence and limitations

The results come mainly from a simulated navigation environment, and the paper gives no systematic quantitative comparisons, so transfer benefits on other tasks or physical robots cannot be inferred.

[Source](https://openai.com/index/learning-a-hierarchy)
