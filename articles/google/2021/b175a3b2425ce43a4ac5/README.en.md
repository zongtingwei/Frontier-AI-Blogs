# Generally Capable Agents Emerge from Open-Ended Play in XLand

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-07-27

This blog introduces DeepMind's paper "Open-Ended Learning Leads to Generally Capable Agents" and the 3D multiplayer game environment XLand. Agents use attention-based neural networks (GOAT), with training tasks dynamically generated and tuned via population based training (PBT), chained across generations. The final generation played roughly 700,000 unique games in 4,000 worlds, experiencing 200 billion training steps, showing zero-shot generalization on unseen hand-designed tasks like hide and seek and capture the flag, plus general heuristic behaviors such as experimentation and tool use.

## Practical use

Demonstrates a training framework combining open-ended task generation with generational bootstrapping, and a percentile-based evaluation method for general capability, useful for research on general RL agents.

## Evidence and limitations

Results are limited to evaluation within the XLand task space; generalization and cooperative behaviors are largely observational, the blog notes intentionality is hard to pin down, and the 30-minute fine-tuning advantage applies only to specific tasks in the paper.

[Source](https://deepmind.google/blog/generally-capable-agents-emerge-from-open-ended-play)
