# Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/25588ee1d48690b33359a08a42fadfe86335aefefeee241d465b8bbd5eaa445c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2020-02-21

This DeepMind technical report presents MuZero, which combines tree search with a learned model to plan without knowing environment rules or dynamics. The model uses representation, dynamics, and prediction functions to iteratively predict reward, policy, and value on latent states trained end-to-end, without reconstructing observations. MuZero reached median 2041.1% and mean 4999.2% human-normalized scores on 57 Atari games with 20B frames, beating model-free R2D2 (median 1920.6%); MuZero Reanalyze achieved median 731% with only 200M frames per game, above IMPALA, Rainbow, and LASER. On rule-free Go, chess, and shogi it matched AlphaZero's superhuman performance, slightly exceeding it in Go (16 residual blocks per node evaluation vs. AlphaZero's 20). Ablations show MCTS-based training beats Q-learning in Ms. Pacman, with effective learning even at 6 simulations per step.

## Practical use

Explains how value-equivalent models avoid model-error accumulation in model-based RL; the report provides the full search algorithm (pUCT rule and value normalization), network architecture, hyperparameters, and TPU configurations for reproduction or improvement; Reanalyze is a concrete reference for improving sample efficiency.

## Evidence and limitations

Results are limited to board games and Atari; the dynamics function is deterministic, with stochastic extensions left to future work, and the method does not directly apply to imperfect-information games like poker. Search performance in Atari plateaus around 100 simulations, model inaccuracy in visually complex domains limits planning benefits, and MuZero scores 0 or near 0 on sparse-exploration games such as Montezuma's Revenge.

[Source](https://arxiv.org/pdf/1911.08265)
