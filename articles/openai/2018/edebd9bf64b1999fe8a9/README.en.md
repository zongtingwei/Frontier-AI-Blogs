# Variational Option Discovery Algorithms

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-26

The abstract proposes VALOR, linking variational option discovery to variational autoencoders: the policy encodes contexts sampled from a noise distribution into trajectories, and a decoder recovers the context from the full trajectory. The work also introduces a curriculum that gradually increases the number of contexts based on decoder performance, reported to stabilize training of VALOR and existing methods so a single agent learns more behavior modes than under a fixed context distribution. It also examines the method's limitations and downstream uses.

## Practical use

A research reference for unsupervised discovery of diverse behaviors, especially for thinking about controlling skill-learning difficulty via trajectory distinguishability and adaptive curricula.

## Evidence and limitations

Only the abstract is available, with no experimental environments, behavior-mode counts, or downstream results; the mention of examining downstream applicability does not mean the learned options have been shown to generally improve downstream tasks.

[Source](https://openai.com/index/variational-option-discovery-algorithms)
