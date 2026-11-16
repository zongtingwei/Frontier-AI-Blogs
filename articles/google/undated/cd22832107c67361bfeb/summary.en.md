---
article_id: cd22832107c67361bfeb
source_content_hash: 469a08805b36be896f633e6ded6a31a0af87149d1f1c6448633b8a3d741b9d19
source_summary_hash: bbec922169e0fc735b98657d81711ad338b7e2e5b4736c6ed48e31998fd45efe
generated_at: '2026-11-16T15:51:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Starting from random play

  and given no domain knowledge except the game rules, AlphaZero convincingly defeated

  a world champion program'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:42+00:00'
  input_hash: 5be9f2461112472e4673b261499fb294da38178757f1e6a94ca50513ac69977b
---

# A general reinforcement learning algorithm that masters chess, shogi and Go through self-play

AlphaZero is a generalized self-play reinforcement learning algorithm, a universal version of AlphaGo Zero: a deep neural network takes board positions as input and outputs move probabilities and expected outcome, combined with a general Monte Carlo tree search, using no domain knowledge beyond the game rules, no opening books or endgame tables. Changes from AlphaGo Zero include estimating expected results (to handle draws in chess and shogi), dropping the board-symmetry assumption, and maintaining a single continuously updated network. All three games used the same architecture (19 residual blocks, 256 convolutional filters) and hyperparameters except exploration noise and learning rate schedules; training ran 700,000 steps each (chess ~9 hours, shogi ~12 hours, Go ~13 days) using 5,000 first-generation TPUs for self-play and 16 second-generation TPUs for training. AlphaZero beat 2016 TCEC champion Stockfish 8 155-6 in 1000 chess games, beat 2017 CSA champion Elmo with 91.2% overall win rate (98.2% playing Black) in shogi, and beat AlphaGo Zero with a 61% win rate in Go. It searched only ~60,000 positions per second (Stockfish ~60 million, Elmo ~25 million); with thinking time compressed to 1/10 of its opponent's it still beat Stockfish, but with 1/100 the time it scored only 46% against Elmo, not winning overall.

## Practical use

Useful for understanding the specific algorithmic differences between AlphaZero and AlphaGo Zero (expected-result estimation, removal of symmetry assumptions, single continuously updated network), training configurations, and match evaluation conditions. The supplementary materials provide pseudocode, input/action representation details, and roughly 310 complete game records, suitable as a reference for reproducing or teaching combined self-play RL and MCTS.

## Evidence and limitations

Results cover only chess, shogi, and Go, fully information games with known rules and two players, and cannot be directly generalized to other domains. Opponent programs ran on their designed hardware (44 CPU cores) while AlphaZero used TPUs, so hardware is not directly comparable; match and Elo results were reported by the authors, with Stockfish/Elmo versions and time controls per the original settings, and training time reflects the hardware of that era, not current reproduction costs.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphazero-shedding-new-light-on-chess-shogi-and-go/alphazero_preprint.pdf)
