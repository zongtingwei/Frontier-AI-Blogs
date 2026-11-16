---
article_id: 5bce7d92187886697b45
source_content_hash: 23d61d4385363efbfac75762e0c48d0674bba60ba665b9f38b5507b65f97711c
source_summary_hash: 96e0d24c706744bcf6cccffef994ac9f7b56d4f5d23abdf9f6fd44ee8b3a5b6d
generated_at: '2026-11-16T11:12:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: DeepNash uses a novel approach, based on game theory and model-free
  deep reinforcement learning.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:04+00:00'
  input_hash: 60638f46ddb952433dbe5f6af1cd91d66eaeec645f0691ffe1d230eb491a008b
---

# DeepNash Masters Stratego with Game Theory and Deep Reinforcement Learning

Published in Science, DeepNash learned the imperfect-information board game Stratego from scratch through self-play. Rather than explicitly modelling an opponent's private state or using Monte Carlo tree search, it employs Regularised Nash Dynamics (R-NaD) to move towards a Nash equilibrium. The official report states that it won more than 97% of games against leading Stratego bots and 84% against top human experts on Gravon, earning an all-time top-three ranking while developing randomised deployments, information-gathering, and bluffing.

## Practical use

It provides a reproducible case study for imperfect-information, long-horizon, two-player zero-sum games, with open-source R-NaD code supporting research into equilibrium learning and strategic randomisation.

## Evidence and limitations

The win rates are limited to the listed bots, Gravon matches, and platform ranking at that time; Stratego performance does not establish effective real-world decision-making. R-NaD can be directly applied to other two-player zero-sum games, but multi-participant uses such as traffic management remain proposals without reported results.

[Source](https://deepmind.google/blog/mastering-stratego-the-classic-game-of-imperfect-information)
