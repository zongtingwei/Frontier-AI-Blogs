# OpenAI Five: Training and Evaluating Large-Scale Deep Reinforcement Learning in Dota 2

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/9af6c436cf61b4e48fadfebe067d5e1779fff4d687ccbe59ca9e5abb1e1a6b70.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-03-10

OpenAI Five addresses long horizons, partial observability, and high-dimensional action spaces with a policy network shared by five heroes, containing approximately 159 million parameters and a 4,096-unit LSTM, trained using PPO, generalized advantage estimation, and manually shaped rewards; 80% of games use self-play against the current policy and 20% use historical opponents, while a distributed system separates game sampling, inference, and optimization to support batches on the order of a million time steps. A parameter-transfer tool called surgery sustains training through changes to model architecture, observations, and game rules; after ten months, the system defeated then-world champion OG 2–0 and achieved a 99.4% win rate across 7,257 public games, under constrained game settings and counting human forfeits as wins. Rerun, trained from scratch in the final environment, matched the original system with about one-fifth of its optimization compute and subsequently exceeded a 98% win rate against it; early ablations found sublinear speedups from larger batches and substantial learning slowdowns from stale data and excessive sample reuse, while extending mature policies' reward-discount horizons to 6–12 minutes improved performance, without establishing that these patterns hold across all training stages or other tasks.

## Practical use

The report informs long-horizon multi-agent reinforcement learning systems through decoupled sampling and optimization, monitoring of policy-version lag and sample reuse, historical opponent pools, and behavior-preserving parameter transfers for continued iteration. The Rerun comparison also helps distinguish exploratory development costs from the computational requirements of the final training configuration.

## Evidence and limitations

Evaluation supports only 17 heroes, excludes some items or mechanics requiring control of multiple units, uses structured game-state inputs and scripts for purchases, skill upgrades, and courier control rather than human operating conditions, and includes 3,140 forfeits among 7,215 public-match wins. Most ablations concern smaller-scale early training without repeated runs or separate tuning for each configuration; compute figures cover optimization alone rather than total project costs, training continued through surgery ultimately underperforms training from scratch, and cross-task generalization remains an author hypothesis.

[Source](https://arxiv.org/pdf/1912.06680)
