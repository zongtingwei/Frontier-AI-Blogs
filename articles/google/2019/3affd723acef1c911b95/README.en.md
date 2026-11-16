# AlphaStar: League-Based Training for StarCraft II

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-01-24

The blog reports that AlphaStar defeated MaNa 5–0 under professional match conditions on December 19, after also defeating TLO 5–0; the system trained directly from raw game data through supervised and reinforcement learning. Its network combined a Transformer, deep LSTM, autoregressive policy head, and pointer network, while league-based multi-agent training explored strategies by branching competitors and adapting objectives; the league ran for 14 days with 16 TPUs per agent and up to 200 years of real-time play per agent. The raw-interface version averaged about 280 APM and a 350-millisecond observation-to-action delay, and the final strategy mixture ran on a single desktop GPU.

## Practical use

It provides a concrete multi-agent league-training example for imperfect information, long sequences, and large action spaces, combining imitation, off-policy actor-critic learning, experience replay, self-imitation, and policy distillation; extensions to weather, language, and safety are research suggestions only.

## Evidence and limitations

Evaluation was restricted to Protoss versus Protoss on CatalystLE in game version 4.6.2 and cannot be generalized to all races or real-world tasks. The match version directly read visible units without camera movement; a camera-interface prototype trained for only seven days lost an exhibition match to MaNa. A full technical paper was still in preparation, and the attribution of superiority primarily reflects the team's analysis.

[Source](https://deepmind.google/blog/alphastar-mastering-the-real-time-strategy-game-starcraft-ii)
