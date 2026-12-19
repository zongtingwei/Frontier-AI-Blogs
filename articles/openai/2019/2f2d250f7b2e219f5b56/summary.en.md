---
article_id: 2f2d250f7b2e219f5b56
source_content_hash: 7394c55f220e37f79fc147540b683a97d7fd813e04759b00f14b783a89d35f99
source_summary_hash: be8c73ac48c4ba67d44758e02bd1f9719b38a663da09a53e50c60a94badaf4e3
generated_at: '2026-12-19T06:35:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 16 simple-to-use procedurally-generated environments which provide
  a direct measure of how quickly
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:21+00:00'
  input_hash: 1d9c39ed04c5f003588838023ac6916e0033f6d50a45074a1d2c6127a5f3b717
---

# Procgen Benchmark

OpenAI released the Procgen Benchmark, 16 procedurally generated environments that directly measure how quickly reinforcement learning agents learn generalizable skills, with each environment able to generate separate training and test sets. In official experiments, PPO was trained for 200 million steps on training sets ranging from 100 to 100,000 levels; agents clearly overfit on small training sets in nearly all environments, and some environments required up to 10,000 levels to close the generalization gap, with the team reporting that 500–1,000 distinct levels are typically needed to generalize to new levels. The environments support easy and hard difficulty modes, with easy requiring roughly one-eighth of the training resources.

## Practical use

Useful for comparing the generalization ability and sample efficiency of different RL algorithms, and its findings on training set size versus generalization gap serve as a reference for designing RL benchmarks that require diverse environment distributions.

## Evidence and limitations

Results come from OpenAI's own PPO experiments in these environments, which are 2D game-like settings emphasizing visual recognition and low-level motor control; the reported level-count thresholds and performance trends are team-reported, and applicability to complex environments (such as Dota- or StarCraft-like settings) was not verified.

[Source](https://openai.com/index/procgen-benchmark)
