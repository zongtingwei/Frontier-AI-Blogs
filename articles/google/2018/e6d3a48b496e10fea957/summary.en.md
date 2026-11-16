---
article_id: e6d3a48b496e10fea957
source_content_hash: 2c2f113c74701c390a098535795c68e379cb857e4dc9d1d8f2913012c80ec352
source_summary_hash: 0f8a76ef9a5ff75c436ff7ac745ca397c2eb30682976844c059f505a80a1b341
generated_at: '2026-11-16T11:06:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a single agent that can play a whole set of 57 diverse Atari video
  games
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:20+00:00'
  input_hash: 13042e4fa397c55f28adc9b4a2e1e952f8dbca23958dd7b6bc2f57f943871147
---

# PopArt: Preserving Outputs Precisely while Adaptively Rescaling Targets

This DeepMind blog introduces PopArt, a technique addressing how differing reward scales in multi-task reinforcement learning cause agents to favor tasks with arbitrarily larger rewards. PopArt estimates the mean and spread of targets (such as game scores) and normalizes them to stabilize learning, while compensating network updates so previously learned outputs are preserved. Applied to IMPALA, a single agent trained with PopArt achieved above-human median performance across 57 diverse Atari games.

## Practical use

Explains the concrete mechanism of adaptive reward normalization in multi-task RL and why it outperforms reward clipping, illustrated by the Ms. Pac-Man example where clipping causes agents to only eat pellets.

## Evidence and limitations

Results come from DeepMind's experiments at the time and the arXiv paper (1809.04474), limited to 57 Atari games and the IMPALA architecture; the blog reports no validation on real-world multi-modal domains.

[Source](https://deepmind.google/blog/preserving-outputs-precisely-while-adaptively-rescaling-targets)
