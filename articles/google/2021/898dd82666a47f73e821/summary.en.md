---
article_id: 898dd82666a47f73e821
source_content_hash: 91d7e92533929efb698fdaeaa9310b9010833439cbe4194133fd0599d0c5e3f4
source_summary_hash: 80432f62e21c484573212055481ad653533cfcf6cdc88c3e755dc3907c004c16
generated_at: '2026-11-16T11:07:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a scalable evaluation suite for multi-agent reinforcement learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:11+00:00'
  input_hash: bf1392bc25df19bdb27bf4481108b879a53160a572b1186dad5d56b139c747a3
---

# Melting Pot: an evaluation suite for multi-agent reinforcement learning

This blog introduces Melting Pot, a scalable evaluation suite for multi-agent reinforcement learning (MARL) focused on testing agents' generalization to novel social situations. It provides 21 MARL training substrates and over 85 unique held-out test scenarios covering cooperation, competition, deception, reciprocation, and trust, and uses performance on these scenarios to rank algorithms.

## Practical use

Gives MARL researchers a systematic benchmark for social generalization, usable to compare algorithms on interacting with unfamiliar individuals including humans; code is available on GitHub.

## Evidence and limitations

The suite was, per the blog, planned to be maintained and extended; scores reflect social generalization on specific test scenarios and do not equate to real-world deployment performance.

[Source](https://deepmind.google/blog/melting-pot-an-evaluation-suite-for-multi-agent-reinforcement-learning)
