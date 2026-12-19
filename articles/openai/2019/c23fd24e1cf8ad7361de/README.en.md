# Safety Gym

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-21

OpenAI released Safety Gym, a suite of environments and tools for measuring progress on reinforcement learning agents' adherence to safety constraints during training. It includes three robots (Point, Car, Doggo), three tasks (Goal, Button, Push) at two difficulty levels each, where agents navigate cluttered environments and unsafe behaviors like collisions incur a cost separate from the task reward. OpenAI also released the Safety Starter Agents codebase and benchmarked PPO, TRPO, their Lagrangian-penalized variants, and CPO.

## Practical use

Useful for researching and comparing constrained RL algorithms on safe exploration; the official benchmark results and learning curves (using metrics like average episode return and total cost) provide a starting point for building experiments, and the accompanying code supports reproduction and follow-up research.

## Evidence and limitations

The benchmark results are preliminary, covering only the listed algorithms and simulation environments in the suite, and do not reflect real-world safety; the finding that Lagrangian methods outperform CPO overturns a prior result in the field and needs further validation; the hardest environments may be too difficult for existing techniques at the time.

[Source](https://openai.com/index/safety-gym)
