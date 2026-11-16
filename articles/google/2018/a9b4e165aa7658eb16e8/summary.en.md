---
article_id: a9b4e165aa7658eb16e8
source_content_hash: c77e2fa25a21e8c489aed3977429caee72d2a47cd061e658809e3bae527f6835
source_summary_hash: eb701e38232fb986ba48227bcb18de4325f072758caf4ff8d26fb0e0eeb816ae
generated_at: '2026-11-16T11:05:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it can process one-to-two orders of magnitude more experience compared
  to similar agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:55+00:00'
  input_hash: 1323f63cf2fd004b7d7ce06906d4875fb4c8e6d6aa862d49e3246bc11811eed0
---

# Scalable agent architecture for distributed training: IMPALA and V-trace with DMLab-30

The blog announces DMLab-30, a set of 30 diverse tasks built on the open-source DeepMind Lab environment with unified visual and action spaces, and the Importance Weighted Actor-Learner Architecture for multi-task training. The architecture fully decouples acting and learning: actors only collect experience while one or more central learners compute gradients, with a new off-policy correction called V-trace compensating for policy lag. According to the official report, it processes one-to-two orders of magnitude more experience than similar agents, is 10 times more data efficient than distributed A3C on DMLab-30 with double the final score, and throughput scales almost linearly with the number of actors and learners.

## Practical use

Explains the design of large-scale distributed RL (decoupled actor-learner, off-policy correction) with concrete throughput and data-efficiency figures; DMLab-30 can serve as a benchmark for multi-task RL research.

## Evidence and limitations

Efficiency and score figures come from DeepMind's own report and are limited to comparisons in the described environments such as DMLab-30; software availability reflects the time of publication and is not guaranteed today.

[Source](https://deepmind.google/blog/scalable-agent-architecture-for-distributed-training)
