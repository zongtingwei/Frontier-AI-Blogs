# Robots That Learn

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-16

The article describes a system trained entirely in simulation and deployed on a physical robot that can perform block-stacking tasks from different initial configurations based on a single VR demonstration. It combines a vision network that estimates object positions (trained with randomized simulated images) and an imitation network that understands demonstrations (trained on paired trajectories of the same task, using attention to handle demos of varying length). The authors also found that injecting moderate noise into scripted policy outputs and providing recovery examples after errors were important for learning robust stacking behavior.

## Practical use

Provides concrete design references for combining vision sim-to-real transfer, single-demonstration conditioned control, and recovery behavior training, especially for analyzing how training data supports task generalization.

## Evidence and limitations

A single demonstration refers to a new-task input at test time; training still used dozens of tasks with thousands of demonstrations each. Physical demonstrations are mainly block stacking and do not indicate general manipulation ability.

[Source](https://openai.com/index/robots-that-learn)
