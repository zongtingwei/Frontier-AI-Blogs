---
article_id: 0a7dbc379dad045f4011
source_content_hash: f313681cdbb097f1dbf4269a73f9ce28a3d36d759a96f685172b83d37996c732
source_summary_hash: 7cabbe264ce04baa8c3631d15f981af4cfada7c64c80c49c4dd1a6dcbadc221c
generated_at: '2026-11-16T15:50:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves superhuman performance in a range of challenging and visually
  complex domains, without
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 732172ed3ce6eea82a97d7fe63e9d807819f7acb2f86844f680b8f0f3ee70d59
---

# Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model

This DeepMind technical report presents MuZero, which combines tree search with a learned model to plan without knowing environment rules or dynamics. The model uses representation, dynamics, and prediction functions to iteratively predict reward, policy, and value on latent states trained end-to-end, without reconstructing observations. MuZero reached median 2041.1% and mean 4999.2% human-normalized scores on 57 Atari games with 20B frames, beating model-free R2D2 (median 1920.6%); MuZero Reanalyze achieved median 731% with only 200M frames per game, above IMPALA, Rainbow, and LASER. On rule-free Go, chess, and shogi it matched AlphaZero's superhuman performance, slightly exceeding it in Go (16 residual blocks per node evaluation vs. AlphaZero's 20). Ablations show MCTS-based training beats Q-learning in Ms. Pacman, with effective learning even at 6 simulations per step.

## Practical use

Explains how value-equivalent models avoid model-error accumulation in model-based RL; the report provides the full search algorithm (pUCT rule and value normalization), network architecture, hyperparameters, and TPU configurations for reproduction or improvement; Reanalyze is a concrete reference for improving sample efficiency.

## Evidence and limitations

Results are limited to board games and Atari; the dynamics function is deterministic, with stochastic extensions left to future work, and the method does not directly apply to imperfect-information games like poker. Search performance in Atari plateaus around 100 simulations, model inaccuracy in visually complex domains limits planning benefits, and MuZero scores 0 or near 0 on sparse-exploration games such as Montezuma's Revenge.

[Source](https://arxiv.org/pdf/1911.08265)
