# Spinning Up in Deep RL

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-11-08

OpenAI released Spinning Up in Deep RL, an educational resource covering RL terminology and foundational theory, code implementations of algorithms, a topic-organized list of important papers, and exercises. The repository provides short, self-contained implementations of six algorithms (VPG, TRPO, PPO, DDPG, TD3, SAC) compatible with Gym's Classic Control, Box2D, and MuJoCo environments. The resource was incorporated into the 2019 Scholars and Fellows program curriculum, with plans for intensive software support in the first three weeks after release and a major review around April 2019, roughly six months later.

## Practical use

Well suited for self-studying deep RL for people with software engineering backgrounds but no machine learning experience: readers can learn how theory translates into code through the documentation, build intuition by running minimal implementations, and extend their reading by topic via the paper list.

## Evidence and limitations

The post describes the resource as of its late-2018 release, and the actual support schedule should be confirmed against official reports. Code implementations prioritize clarity over modularity, with reuse limited to logging and parallelism utilities, so the library does not offer the features of a full production-grade RL library.

[Source](https://openai.com/index/spinning-up-in-deep-rl)
