---
article_id: 43467856dbd3a568a5e2
source_content_hash: 2067821dc42bd22b3f2273b71c5160103f76723202ade05a099c73eb23c13b95
source_summary_hash: af6470afa0c96d5c659c8e41ab1e1626ea192a1af49dfcd116a4d153523facbf
generated_at: '2026-11-16T15:50:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: AlphaZero achieved within 24 hours a superhuman level of play in the
  games of chess and shogi
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:42+00:00'
  input_hash: b4462f2ab004884bcd93693bf1036060d896d7959b84afe16d36983070f895b3
---

# Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm (AlphaZero)

The AlphaZero algorithm generalizes AlphaGo Zero's self-play reinforcement learning to chess, shogi, and Go with no domain knowledge beyond game rules, replacing hand-crafted evaluation and alpha-beta pruning with a deep neural network combined with a general MCTS search, trained from random initialization. Each run involved 700,000 training steps (batch size 4,096) using 5,000 first-generation TPUs for self-play and 64 second-generation TPUs for training, taking about 9 hours for chess, 12 for shogi, and 34 for Go. In 100-game matches at 1 minute per move, AlphaZero beat Stockfish 28–72–0, beat Elmo with 90 wins and 8 losses, and defeated AlphaGo Zero trained for 3 days; it surpassed Stockfish after about 4 hours (300k steps) and Elmo within 2 hours (110k steps). Despite evaluating only 80,000 positions per second in chess versus Stockfish's 70 million, its MCTS scales better with thinking time. The report details changes from AlphaGo Zero—optimizing expected outcome rather than win/loss, no symmetry augmentation, a single continuously updated network, and shared hyperparameters across games—and notes AlphaZero independently favors popular human openings, with five stated boundaries on domain knowledge (rule encoding, input/output plane structures, etc.).

## Practical use

Useful for understanding AlphaZero's specific algorithmic changes relative to AlphaGo Zero, its input/action representations (such as the 8×8×73 move encoding), training and evaluation setups, and the comparison between neural-network MCTS and alpha-beta search; the appendix games and opening statistics serve as material for qualitative play analysis.

## Evidence and limitations

Results reflect the specific 2017 hardware and software setup (TPU counts, Stockfish 8 and Elmo WCSC27 opponents, 1 minute per move with pondering disabled) and do not represent current programs; match samples are limited (100 games each), Elo scaling is compressed by draws, and the report does not incorporate conventional engines' opening books or endgame tablebases, which the authors leave to future work.

[Source](https://arxiv.org/pdf/1712.01815)
