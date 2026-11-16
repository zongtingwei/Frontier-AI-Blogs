---
article_id: b3056f19030fb540c494
source_content_hash: 695cd7ce87308accaea7a673bd6bc912da2123f49fad3efc35184738895197d3
source_summary_hash: f5f95f1784096e1f61e42494e3b311181e88e353de1a65b8508edc6d08af1843
generated_at: '2026-11-16T11:12:00+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the first deep reinforcement learning agent to obtain a score that
  is above the human baseline
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:00+00:00'
  input_hash: 0f25710901ddb3e47b6354560001385ca16f01b7cc29f6956d6c3c942add644c
---

# Agent57: Surpassing the Human Baseline Across Atari57

The blog introduces Agent57 as the first deep reinforcement learning agent to score above the human baseline on all 57 Atari 2600 games. Building on Never Give Up's long- and short-term novelty rewards and distributed off-policy learning, it adds a meta-controller that uses sliding-window UCB to select each actor's exploration preference and reward time horizon. It improves mean and median performance as well as fifth-percentile performance on the hardest games.

## Practical use

It provides a reference for adaptively balancing exploration, exploitation, and reward time horizons, and shows why evaluation should examine worst-percentile results and per-game coverage rather than averages alone.

## Evidence and limitations

The findings are limited to Atari57. The official report notes substantial computation and training time, room for better data efficiency and average performance, and results far from optimal in some games; they do not establish general intelligence.

[Source](https://deepmind.google/blog/agent57-outperforming-the-human-atari-benchmark)
