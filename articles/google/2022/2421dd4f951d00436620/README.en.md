# Discovering Agents in Systems Through Causal Discovery

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-18

Discovering Agents introduces the first formal causal definition of agency: agents adapt their policies when the way their actions influence the world changes. Using a mouse seeking cheese on an icy floor as an example, the paper presents algorithms for discovering a mechanised causal graph from interventional data, converting it into a game graph and causal influence diagram, and translating back under additional assumptions. These procedures support identifying agents and analyzing their incentives.

## Practical use

The tools can help check whether causal influence diagrams match training setups before training, adding experimental grounding to analyses of agent incentives and safety properties and helping correct causal modeling errors.

## Evidence and limitations

The approach depends on interventional experiments and causal discovery, and Algorithm 3 requires additional assumptions. The blog demonstrates improved analysis of example systems rather than universal validation across real-world or AGI systems.

[Source](https://deepmind.google/blog/discovering-when-an-agent-is-present-in-a-system)
