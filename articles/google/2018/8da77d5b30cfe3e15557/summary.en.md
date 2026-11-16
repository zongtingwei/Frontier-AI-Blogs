---
article_id: 8da77d5b30cfe3e15557
source_content_hash: 63063d4807154e18eabc388c4fcbbdcb58b6d9d8c77ffae2753c82417f04d6fb
source_summary_hash: 2a7204fedb5f1ce707ec9e4ee3ca250cb3d34ab7e65b00edcec51577ff28d20d
generated_at: '2026-11-16T11:05:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: winning 155 games and losing just six games out of 1,000
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:54+00:00'
  input_hash: 79b11b74280d89b7ddf5396362fa6fb470f8377fc99e007717a00fa720c0c534
---

# AlphaZero: Shedding new light on chess, shogi, and Go

The blog presents the full AlphaZero evaluation published in Science. AlphaZero is a single system that mastered chess, shogi, and Go from random play and the basic rules via reinforcement learning from self-play, training for roughly 9 hours (chess), 12 hours (shogi), and 13 days (Go). In testing, AlphaZero beat the 2016 TCEC world champion Stockfish with 155 wins and 6 losses out of 1,000 games (each program ran on hardware for which it was designed: Stockfish/Elmo on 44 CPU cores, AlphaZero on one machine with 4 first-generation TPUs and 44 CPU cores, at 3 hours per game plus 15 seconds per move); it won 91.2% of games against shogi's Elmo and 61% against AlphaGo Zero. Its search examines only about 60 thousand positions per second in chess, versus roughly 60 million for Stockfish. Analysts found it plays a highly dynamic style, sacrificing material for long-term gains, independently discovering human motifs like openings and king safety while also developing unconventional strategies.

## Practical use

Shows how a general algorithm combining a deep neural network with MCTS, replacing hand-crafted heuristics, can self-learn across multiple perfect-information games; its games can be studied for differences between machine and human play, and the blog notes its analysis was used for commentary on the Carlsen–Caruana World Chess Championship and explored in the book Game Changer.

## Evidence and limitations

Results rest on the organisers' specified match conditions (specific hardware, time controls, opponent versions); the Go comparison is against AlphaGo Zero rather than human champions; qualitative assessments of playing style come from invited grandmasters' analysis and are subjective interpretations; generalisation to any perfect-information game was speculation at the time.

[Source](https://deepmind.google/blog/alphazero-shedding-new-light-on-chess-shogi-and-go)
