---
article_id: 9a9e60f0e8dd849abe0c
source_content_hash: 90368b13fcb2f92488c366e60cc0a2e84383bccf7c2b51eb86f3f75b34ea4acc
source_summary_hash: a775434a6f34d91cb7e4c3d64b389109857e790d759c5eb48ff9b86c86092d4a
generated_at: '2026-11-16T11:05:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: each connection is protected from modification by an amount proportional
  to its importance
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  input_hash: c323f354f2cfad14d25dd545df444acd6592927740b4803e77cbdd07ced0d676
---

# Elastic Weight Consolidation: mitigating catastrophic forgetting in neural networks

The blog introduces Elastic Weight Consolidation (EWC), an algorithm addressing 'catastrophic forgetting', where neural networks overwrite previous knowledge when learning a new task. Inspired by synaptic consolidation in neuroscience, it computes each connection's importance after learning a task and protects connections from modification in proportion to that importance. In sequential Atari game experiments, an agent without EWC barely learns a single game, while with EWC it can learn several games one after another.

## Practical use

It offers a low-overhead continual learning method published in PNAS, directly useful for readers studying multi-task learning, incremental agent learning, and tests of synaptic consolidation theory.

## Evidence and limitations

Experiments were limited to sequential Atari game learning and similar settings; the blog gives no broader task results. Effectiveness depends on the importance estimates, making it a methodological reference rather than a universal solution.

[Source](https://deepmind.google/blog/enabling-continual-learning-in-neural-networks)
