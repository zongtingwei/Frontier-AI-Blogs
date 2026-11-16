# PopArt-IMPALA: Multi-task Deep RL with Adaptive Normalization — Technical Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/909a80cf8cb7208d74c6ae2fe2ef57d19962899306c0d65f62f7d70bec6892f6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-09-12

The report extends PopArt normalization to the actor-critic setting, yielding PopArt-IMPALA, an update algorithm invariant to reward scale and reward sparsity, to address update imbalance caused by differing return magnitudes across tasks in multi-task RL. It is built on the IMPALA distributed architecture, with a separate value output head and normalization statistics per task, while the policy network is task-agnostic; value heads are used only to reduce variance during training, and the policy is fully task-independent at evaluation. On Atari-57, PopArt-IMPALA reaches a median human-normalized score of 110.7% with reward clipping (107.0%/101.5% without), versus 59.7% and near 0% for the IMPALA baseline; on DmLab-30 it scores 72.8% versus 58.4% for the baseline. The report claims this is the first single agent to exceed median human performance across 57 Atari games, and it introduces a larger action set to fix some DmLab levels that could not be solved. Adding the pixel-control auxiliary task matches the original PopArt-IMPALA's final performance in about 2B frames, a clear data-efficiency gain. Ablations (MultiHead-IMPALA) show the gains come from adaptive normalization rather than added network capacity.

## Practical use

Useful for readers studying multi-task RL, adaptive normalization, and distributed actor-critic training: it gives the full derivation from single-task PopArt to multi-task scale-invariant updates (including the output-preserving parameter transform), implementation details (β=3×10⁻⁴, σ clipping range [0.0001, 1e6]), network architecture, action discretization, and PBT hyperparameters, plus an open-sourced IMPALA implementation for reproduction or porting the normalization scheme. Visualizations of how normalization statistics evolve during training (e.g., crazy climber's µ exceeds 2500 while bowling's stays under 15) help illustrate return-scale differences across games.

## Evidence and limitations

Results are limited to two simulated benchmarks, Atari-57 (with and without reward clipping) and DmLab-30; the authors note parallel learning is harder to realize outside simulation, e.g., on real robots. DmLab-30 scores are capped human-normalized means, the IMPALA baseline action set used is stronger than in the original paper (so results are not directly comparable), pixel-control experiments cover only 3 PBT runs without variance details, and all conclusions reflect evaluations at the time of the report.

[Source](https://arxiv.org/pdf/1809.04474)
