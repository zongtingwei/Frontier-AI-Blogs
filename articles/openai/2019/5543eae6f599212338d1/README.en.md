# Neural MMO: A massively multiagent game environment

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-04

The article introduces Neural MMO, a reinforcement learning environment supporting variable numbers of agents that forage, collect water, and fight for survival in a persistent, non-resetting environment, with survival time as the reward. Preliminary experiments found that increasing the number of simultaneously active agents expands exploration, while adding independent parameterized populations promotes niche differentiation across regions; in adversarial evaluation merging populations from different training servers, policies trained in large-scale settings performed better.

## Practical use

It offers a reference for environment design and evaluation for studying multiagent competition, emergent exploration, and population differentiation, especially for examining how policies adapt to other learners under persistent interaction.

## Evidence and limitations

The conclusions come from specific game rules, simple policy networks, and preliminary experiments; niche differentiation depends on a sufficiently large resource-rich environment, and the results cannot be directly extrapolated to real ecological laws or general intelligence gains.

[Source](https://openai.com/index/neural-mmo)
