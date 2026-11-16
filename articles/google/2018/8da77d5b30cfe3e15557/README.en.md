# AlphaZero: Shedding new light on chess, shogi, and Go

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-12-06

The blog presents the full AlphaZero evaluation published in Science. AlphaZero is a single system that mastered chess, shogi, and Go from random play and the basic rules via reinforcement learning from self-play, training for roughly 9 hours (chess), 12 hours (shogi), and 13 days (Go). In testing, AlphaZero beat the 2016 TCEC world champion Stockfish with 155 wins and 6 losses out of 1,000 games (each program ran on hardware for which it was designed: Stockfish/Elmo on 44 CPU cores, AlphaZero on one machine with 4 first-generation TPUs and 44 CPU cores, at 3 hours per game plus 15 seconds per move); it won 91.2% of games against shogi's Elmo and 61% against AlphaGo Zero. Its search examines only about 60 thousand positions per second in chess, versus roughly 60 million for Stockfish. Analysts found it plays a highly dynamic style, sacrificing material for long-term gains, independently discovering human motifs like openings and king safety while also developing unconventional strategies.

## Practical use

Shows how a general algorithm combining a deep neural network with MCTS, replacing hand-crafted heuristics, can self-learn across multiple perfect-information games; its games can be studied for differences between machine and human play, and the blog notes its analysis was used for commentary on the Carlsen–Caruana World Chess Championship and explored in the book Game Changer.

## Evidence and limitations

Results rest on the organisers' specified match conditions (specific hardware, time controls, opponent versions); the Go comparison is against AlphaGo Zero rather than human champions; qualitative assessments of playing style come from invited grandmasters' analysis and are subjective interpretations; generalisation to any perfect-information game was speculation at the time.

[Source](https://deepmind.google/blog/alphazero-shedding-new-light-on-chess-shogi-and-go)
