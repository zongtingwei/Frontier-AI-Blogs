# Emergent tool use from multi-agent interaction

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-09-17

OpenAI trained two competing teams of agents in a simulated hide-and-seek environment: the blue team hides from the red team's line of sight, and the red team pursues. Using only team win/loss rewards (+1 if all hiders are hidden, otherwise -1), with no direct incentive for tool use, training produced six progressively escalating strategies and counterstrategies, such as building shelters. Training used self-play with Proximal Policy Optimization, entity-centric attention representations, and the training infrastructure from OpenAI Five and Dactyl.

## Practical use

Useful for understanding how multi-agent competition spontaneously generates curriculum-like complex behavior, and for a qualitative comparison with count-based intrinsic motivation exploration methods. The blog also released a set of domain-specific transfer evaluation tasks that can serve as a reference for measuring multi-agent learning progress.

## Evidence and limitations

Results come from a specific simulated environment and large-scale training; the blog notes that large-batch training was key to reaching later strategy phases. Transfer test gains were limited, skill representations were entangled and hard to fine-tune with few samples, and the authors consider the evaluation method's signal still needing validation in more complex environments.

[Source](https://openai.com/index/emergent-tool-use)
