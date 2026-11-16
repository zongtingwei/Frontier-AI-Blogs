---
article_id: 8f579caa3ee4423c4cd5
source_content_hash: 25b910fc4cca7bfa95213751ac836d7e917cf3566e863f69f3376a2a62f291c1
source_summary_hash: ba013c8d22f652cbffc5f558a99ff83bce48d2aeec2f264aa05c1c12ba4ee3d3
generated_at: '2026-11-16T15:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'achieved a median normalised score of 110% and

  on DmLab-30, where it achieved a mean score of 72.8%'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: b034408984104aeac2ed4c309a3767b47fc2d4bfd45d1d423076098f812c1c36
---

# PopArt-IMPALA: Multi-task Deep RL with Adaptive Normalization — Technical Report

The report extends PopArt normalization to the actor-critic setting, yielding PopArt-IMPALA, an update algorithm invariant to reward scale and reward sparsity, to address update imbalance caused by differing return magnitudes across tasks in multi-task RL. It is built on the IMPALA distributed architecture, with a separate value output head and normalization statistics per task, while the policy network is task-agnostic; value heads are used only to reduce variance during training, and the policy is fully task-independent at evaluation. On Atari-57, PopArt-IMPALA reaches a median human-normalized score of 110.7% with reward clipping (107.0%/101.5% without), versus 59.7% and near 0% for the IMPALA baseline; on DmLab-30 it scores 72.8% versus 58.4% for the baseline. The report claims this is the first single agent to exceed median human performance across 57 Atari games, and it introduces a larger action set to fix some DmLab levels that could not be solved. Adding the pixel-control auxiliary task matches the original PopArt-IMPALA's final performance in about 2B frames, a clear data-efficiency gain. Ablations (MultiHead-IMPALA) show the gains come from adaptive normalization rather than added network capacity.

## Practical use

Useful for readers studying multi-task RL, adaptive normalization, and distributed actor-critic training: it gives the full derivation from single-task PopArt to multi-task scale-invariant updates (including the output-preserving parameter transform), implementation details (β=3×10⁻⁴, σ clipping range [0.0001, 1e6]), network architecture, action discretization, and PBT hyperparameters, plus an open-sourced IMPALA implementation for reproduction or porting the normalization scheme. Visualizations of how normalization statistics evolve during training (e.g., crazy climber's µ exceeds 2500 while bowling's stays under 15) help illustrate return-scale differences across games.

## Evidence and limitations

Results are limited to two simulated benchmarks, Atari-57 (with and without reward clipping) and DmLab-30; the authors note parallel learning is harder to realize outside simulation, e.g., on real robots. DmLab-30 scores are capped human-normalized means, the IMPALA baseline action set used is stronger than in the original paper (so results are not directly comparable), pixel-control experiments cover only 3 PBT runs without variance details, and all conclusions reflect evaluations at the time of the report.

[Source](https://arxiv.org/pdf/1809.04474)
