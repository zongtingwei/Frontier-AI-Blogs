# A multi-agent reinforcement learning model of common-pool resource appropriation (DeepMind)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/900efd0f3f74c6a3d3ea2b59a8d8b5ff6e6e98ed5e38ab177ec0934cc6f7c92c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces a 'commons game' simulating common-pool resource appropriation in a 2D grid world: apples (resource flow) regenerate depending on the density of unharvested apples nearby (resource stock), depleted areas stop regenerating, and each episode lasts 1000 steps. Twelve independently learning DQN agents interact in this partially observable Markov game, with a 'time-out beam' mechanic where agents hit by the beam are removed for 25 steps; four social outcome metrics (efficiency, equality via Gini coefficient, sustainability, peace) characterize group behavior, and Schelling diagrams analyze the N-player empirical game. Training proceeds through three phases: a naive random-action phase, a 'tragedy' phase from around episode 900 where per-episode harvest falls below half the initial level, and a mature phase after roughly 1500 episodes in which efficiency and sustainability recover as conflict effectively reduces population size. When only one agent can use the tag action, it learns to claim territory and sustainably harvest within it; maps with natural boundaries (single-entrance areas) more readily produce exclusionary strategies and inequality, with first-mover advantages persisting on maps with uneven resource distribution. Schelling analysis shows tagging becomes dominant late in training, and the Nash equilibrium is socially deficient.

## Practical use

Useful for understanding how deep multi-agent reinforcement learning can substitute for traditional non-cooperative game theory in studying social dilemmas with spatiotemporal dynamics; the four social outcome metrics and Schelling-diagram method can be reused for other general-sum and Markov games with mixed incentives, showing that tracking individual rewards alone is insufficient to judge system state.

## Evidence and limitations

Results come from a highly simplified grid-world simulation with agents lacking negotiation, communication, or advanced cognition, differing from human CPR behavior experiments such as those with fines (Janssen et al.); the findings are emergent phenomena within the model and are only reference points for real-world common-pool resource governance, not directly extrapolable to fisheries, irrigation, or similar settings.

[Source](https://arxiv.org/pdf/1707.06600)
