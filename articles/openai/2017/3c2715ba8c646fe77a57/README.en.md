# Learning a Hierarchy

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-26

This post introduces MLSH (meta-learning shared hierarchies), OpenAI's hierarchical reinforcement learning algorithm, in which a master policy switches among sub-policies every N timesteps (e.g., N=200), compressing roughly 2000 low-level action steps into about 10 high-level actions. The algorithm is trained on a distribution of 9 AntMaze (MuJoCo Ant) mazes, sharing sub-policies and repeatedly training a new master policy for each sampled task; it automatically discovers sub-policies for walking in different directions and crawling, enabling fast learning on unseen navigation tasks.

## Practical use

Shows how meta-learning over a task distribution can automatically discover hierarchical policy structure without hand-designed hierarchies; the post includes MLSH training code and self-built MuJoCo evaluation environments for reproduction or further research.

## Evidence and limitations

Experiments are limited to the AntMaze navigation-style tasks described in the post (a distribution of 9 mazes); results are officially reported, with no other task domains or third-party validation covered.

[Source](https://openai.com/index/learning-a-hierarchy)
