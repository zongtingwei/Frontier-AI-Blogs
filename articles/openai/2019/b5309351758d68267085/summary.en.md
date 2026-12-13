---
article_id: b5309351758d68267085
source_content_hash: 71bf20deef1fad36f56fd43fd7c19414641298dbf9b1ec4d885e2f65421c0e78
source_summary_hash: e6c532ec90bf3eef2e9d494d6f2d21497b85b418602979c575604d3cd5aea382
generated_at: '2026-12-13T13:21:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Neural MMO: A Massively Multiagent Game Environment'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:22:15+00:00'
  input_hash: 588698c7c81bd2ed2649fc6d5edf1eebaa7eb3de00fa8f907cdd03312bcd8c88
---

# Neural MMO: A Massively Multiagent Game Environment for Training and Evaluating Intelligent Agents

This report introduces Neural MMO, a platform modeled on MMORPGs that builds foraging and combat systems on tile maps procedurally generated with Perlin noise fractals, supporting many persistent agents of variable population size, each receiving a reward of 1 per time step survived. Agents observe a 15x15 local map crop and are trained with small fully connected networks (about 50-100k parameters) using policy gradients, Adam (lr=1e-3), and a discount factor of 0.99; each experiment uses 100 worlds, with training run on up to 100 CPU cores for one week over up to 100 million agent trajectories (lifetimes). Tournament experiments show that larger training populations (concurrent agent caps of 16/32/64/128) yield fuller exploration and more robust policies; more non-weight-sharing species lead to clearer niche differentiation, with populations tending to occupy different map regions, and populations trained with combat fully outperform foraging-only populations in tournaments. The platform is promised as fully open source, including a 3D client and visualization tools.

## Practical use

It provides an open-source, persistent, procedurally generated, configurable environment baseline for large-scale multi-agent RL research; its population-size and niche-differentiation experiments can serve as a reference for designing multi-agent competitive environments and tournament-style evaluation, with a Gym wrapper and native API aiding reproduction.

## Evidence and limitations

Results rely on the authors' own simplified tile environment and small fully connected networks, so conclusions are limited to its foraging/combat setup; environment mechanics need manual balance tuning, niche formation depends on environment randomization and can look visually cluttered, and the report offers no comparison against external benchmarks, with tournament evaluation being a self-built protocol.

[Source](https://arxiv.org/pdf/1903.00784)
