---
article_id: 67b2d3546c4ba3218d51
source_content_hash: 9360f6c35e2518475e082abdcee25375484f3b922d50f2c8ed339ef3f8036923
source_summary_hash: a1539f488f162ef20b957ef7cf1a8acd70333eb666d7d6389208f326b15e7cbd
generated_at: '2026-11-16T11:12:29+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The system we describe, ∂ILP, is robust to noise, data-efficient, and
  produces interpretable rules.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:29+00:00'
  input_hash: 4a834c16ff2816750d2b85c2a003cf128d4d90a7fd2772d923b3d074085f2409
---

# ∂ILP: Learning Interpretable Rules from Noisy Data

The blog introduces ∂ILP, which combines deep-learning perception with symbolic program synthesis. It searches program space using gradient descent and revises rules when program outputs conflict with reference data. In a task comparing numbers represented by images, a standard neural network generalized to new images but not unseen digit pairs; ∂ILP learned transitivity of the less-than relation and retained low test error after seeing only 40% of digit pairs.

## Practical use

It explains an approach to combining visual and symbolic generalization with data efficiency and readable, verifiable rules, and offers research direction for integration with reinforcement-learning agents or larger deep-learning modules.

## Evidence and limitations

The evidence concerns the specific induction experiments and the JAIR paper described at the time. The 40% result does not establish a general advantage across tasks, and reinforcement-learning integration remained future work.

[Source](https://deepmind.google/blog/learning-explanatory-rules-from-noisy-data)
