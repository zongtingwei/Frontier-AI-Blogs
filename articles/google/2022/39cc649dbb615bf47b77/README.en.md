# Building Interactive Agents in Video Game Worlds

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-11-23

This DeepMind blog introduces its research framework for training multimodal interactive agents that understand fuzzy human instructions in a video game 'playhouse' environment: first establishing a behavioral prior via imitation of human-human interactions, then training a reward model from human feedback and optimizing agents with reinforcement learning. The project collected more than 25 years of real-time interactions between agents and hundreds of participants; RL-trained agents reached 92% of human performance in similar conditions in 5-minute real-time human evaluations, and after iterating the human feedback and RL cycle, agents outperformed human players on average for some complex instructions such as tower building.

## Practical use

Demonstrates a complete pipeline (imitation-feedback-RL) for training interactive agents with human preferences as reward in open-ended embodied environments; directly useful for research on human-interactive agents and alignment training methods.

## Evidence and limitations

Figures like the 92% come from the blog's reports under specific evaluation conditions and are official results of the time; the research was in its early stages and the environment was a purpose-built playhouse, so results cannot be directly generalized to real products or robotic assistants.

[Source](https://deepmind.google/blog/building-interactive-agents-in-video-game-worlds)
