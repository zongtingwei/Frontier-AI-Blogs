# Safety Gym

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-21

Safety Gym evaluates agents' ability to avoid dangerous behavior while learning, using cost functions and constraints separate from task rewards. The benchmark includes three robots, three task types, and two difficulty levels, comparing unconstrained RL, Lagrangian-penalty methods, and CPO; preliminary results show the hardest environments remain challenging for then-current methods, with Lagrangian methods outperforming CPO. Evaluation tracks task return, per-episode cost, and average cost across training.

## Practical use

Provides environments, algorithm baselines, and evaluation dimensions for safe-exploration experiments, especially for jointly reporting task gains and violation costs during training.

## Evidence and limitations

Safety here is defined mainly by simulation costs such as collisions and cannot be equated to real-system safety guarantees; the algorithm ranking is a preliminary result on this benchmark.

[Source](https://openai.com/index/safety-gym)
