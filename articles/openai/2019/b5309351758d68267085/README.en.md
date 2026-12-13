# Neural MMO: A Massively Multiagent Game Environment for Training and Evaluating Intelligent Agents

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/9ac93133b58f3d21b3644fff75894bd2692b4318a973df79b488b1dff556bcb5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-03-02

This report introduces Neural MMO, a platform modeled on MMORPGs that builds foraging and combat systems on tile maps procedurally generated with Perlin noise fractals, supporting many persistent agents of variable population size, each receiving a reward of 1 per time step survived. Agents observe a 15x15 local map crop and are trained with small fully connected networks (about 50-100k parameters) using policy gradients, Adam (lr=1e-3), and a discount factor of 0.99; each experiment uses 100 worlds, with training run on up to 100 CPU cores for one week over up to 100 million agent trajectories (lifetimes). Tournament experiments show that larger training populations (concurrent agent caps of 16/32/64/128) yield fuller exploration and more robust policies; more non-weight-sharing species lead to clearer niche differentiation, with populations tending to occupy different map regions, and populations trained with combat fully outperform foraging-only populations in tournaments. The platform is promised as fully open source, including a 3D client and visualization tools.

## Practical use

It provides an open-source, persistent, procedurally generated, configurable environment baseline for large-scale multi-agent RL research; its population-size and niche-differentiation experiments can serve as a reference for designing multi-agent competitive environments and tournament-style evaluation, with a Gym wrapper and native API aiding reproduction.

## Evidence and limitations

Results rely on the authors' own simplified tile environment and small fully connected networks, so conclusions are limited to its foraging/combat setup; environment mechanics need manual balance tuning, niche formation depends on environment randomization and can look visually cluttered, and the report offers no comparison against external benchmarks, with tournament evaluation being a self-built protocol.

[Source](https://arxiv.org/pdf/1903.00784)
