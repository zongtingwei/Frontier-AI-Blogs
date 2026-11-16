# Capture the Flag: the emergence of complex cooperative agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-05-30

The blog reports research published in Science on multi-agent reinforcement learning: the For The Win (FTW) agents achieved human-level performance in Quake III Arena Capture the Flag. The method uses a population of agents, each learning its own internal reward via a two-tier optimisation process, and operating at fast and slow timescales; agents learn only from pixel observations and a single win/loss signal per match, with map layouts changing between matches. In a tournament with 40 human players, FTW exceeded human win-rates and was rated more collaborative; even with a 267 ms observation delay (comparable to human reaction times), strong human players won only 21% of games. Unsupervised analysis found emergent human-like behaviours such as teammate following and opponent-base camping, plus neurons directly coding for specific game states. The blog also reports extending the methods to the full game of Quake III Arena, and notes these ideas later formed a foundation of the AlphaStar agent.

## Practical use

Demonstrates concrete design and results of population-based multi-agent RL, internal reward learning, and two-timescale architectures, useful for studying cooperative-competitive learning in complex environments and for analysing emergent agent behaviours (e.g., neural activation clustering).

## Evidence and limitations

Results are limited to Quake III Arena CTF and its variants plus the team's self-reported extensions; human win-rate data come from a specific 40-player tournament setup; the full-game extension is an initial result as reported at the time, without detailed evaluation.

[Source](https://deepmind.google/blog/capture-the-flag-the-emergence-of-complex-cooperative-agents)
