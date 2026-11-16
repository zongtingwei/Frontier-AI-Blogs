# MuZero learns models and plans in four game domains without rules

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-12-23

MuZero learns only value, policy, and reward with deep networks and combines them with lookahead tree search, without being given the rules. It reportedly surpassed prior algorithms on Atari and matched AlphaZero's superhuman performance in Go, chess, and shogi. MuZero Reanalyze reused its model for replanning 90% of the time; Go strength rose by more than 1,000 Elo when thinking time increased from 0.1 to 50 seconds per move, while Ms Pac-Man experiments linked more planning simulations to faster learning and better final performance.

## Practical use

It offers a concrete architecture for learned planning under unknown dynamics and a basis for experiments on value-policy-reward modeling, tree search, planning budgets, and model reuse.

## Evidence and limitations

Results are confined to game benchmarks and specified training settings. Robotics and industrial uses are future possibilities without real-world validation here, and gains in Elo and performance require additional computation and simulations.

[Source](https://deepmind.google/blog/muzero-mastering-go-chess-shogi-and-atari-without-rules)
