# AlphaStar Reaches Grandmaster Level in StarCraft II via Multi-Agent Reinforcement Learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-10-30

The blog reports follow-up AlphaStar research: under professionally approved constraints (a camera interface and a cap of 22 agent actions per 5 seconds), the agent played anonymously on the official Battle.net ladder and achieved Grandmaster level for all three races (Protoss, Terran, and Zerg), ranking above 99.8% of active players. Core techniques include League training (main agents alongside exploiter agents that expose their weaknesses), imitation learning to initialise policies with distillation to prevent forgetting, and a new off-policy reinforcement learning algorithm.

## Practical use

Understand concrete methods for open-ended learning in vast action spaces (up to 10^26 possible actions per time step): how the League mechanism addresses forgetting and strategy cycles in self-play, and how imitation learning and latent variables guide exploration; methodologically valuable for multi-agent reinforcement learning researchers.

## Evidence and limitations

Results are limited to the StarCraft II game environment and were obtained under artificially imposed action-rate and view restrictions; the blog also quotes professional players noting the system still has identifiable weaknesses. The blog expresses only hope—not demonstrated validation—that these methods may transfer to real-world domains.

[Source](https://deepmind.google/blog/alphastar-grandmaster-level-in-starcraft-ii-using-multi-agent-reinforcement-learning)
