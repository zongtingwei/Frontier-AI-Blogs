# Plan online, learn offline: Efficient learning and exploration via model-based control

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-11-05

The summary proposes the POLO framework, combining local trajectory optimization, global value function learning, and exploration for agents with an internal model that must act and learn continuously. Trajectory optimization helps cope with value approximation error and stabilizes learning, while the value function shortens planning horizons; with uncertainty estimation enabling temporally coordinated exploration, the system solved simulated tasks including humanoid locomotion and in-hand dexterous manipulation using an amount of interaction experience equivalent to a few minutes of real-world time.

## Practical use

A research reference for combining model predictive control with value learning, focused on exploiting their complementarity to improve planning, sample efficiency, and exploration.

## Evidence and limitations

Only a summary was provided, with no specific benchmark numbers or implementation details. The few-minutes figure refers to equivalent interaction experience, not actual training time, and task results come from simulated environments.

[Source](https://openai.com/index/plan-online-learn-offline)
