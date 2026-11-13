# Benchmarking Safe Exploration in Deep Reinforcement Learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-21

The paper argues safe exploration should be a major RL research direction, since agents learn by trial and error while settings like robotics cannot tolerate errors that harm humans. It makes three contributions: proposing constrained RL as the main formalism for safe exploration, introducing the high-dimensional Safety Gym environments for continuous control, and benchmarking several constrained deep RL algorithms to establish baselines. The authors expect limitations of world simulation may drive more training directly in real environments.

## Practical use

Helps readers decompose safe exploration into formal constraints, reusable test environments, and algorithm baselines, serving as an entry point for research topics and evaluation design.

## Evidence and limitations

Only an abstract is available, with no algorithm names, concrete results, or safety guarantees; the trend toward real-environment training is the authors' expectation, not a fact verified in the paper.

[Source](https://openai.com/index/benchmarking-safe-exploration-in-deep-reinforcement-learning)
