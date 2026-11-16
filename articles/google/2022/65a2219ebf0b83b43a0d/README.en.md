# Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning (Fruit Market)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-16

This DeepMind blog post describes the Fruit Market multi-agent environment: agents in a physical world produce, consume, and trade apples and bananas, with production skill and preference for each fruit misaligned so trading benefits both parties. Experiments show deep RL agents learn to trade, and their responses to supply and demand shifts align with microeconomic theory predictions; in scenarios where fruits grow in different areas, price regions emerge reflecting local abundance, and some agents learn arbitrage by transporting fruit between regions. The environment is planned for the next release of the Melting Pot suite.

## Practical use

Provides a simulated environment for studying economic behaviors such as trade, bargaining, and specialization in multi-agent RL, usable for investigating how agents learn economic decisions from experience and as a tool for agent-based computational economics; the environment can be reproduced via Melting Pot.

## Evidence and limitations

Conclusions come from a simulation with simplified rules (two fruits, misaligned skills and preferences) that differ from real economies; the observed 'rational decisions' are agreement between model behavior and theoretical curves, of reference value only, and cannot directly establish real market mechanisms.

[Source](https://deepmind.google/blog/emergent-bartering-behaviour-in-multi-agent-reinforcement-learning)
