# Fast reinforcement learning through the composition of behaviours

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-10-12

The blog introduces the generalised policy evaluation (GPE) and generalised policy improvement (GPI) framework published in PNAS: based on successor features, an agent stores multiple feature statistics per policy (e.g., coffee quality, distance), can immediately evaluate known policies under any preference combination, and can "stitch together" policies to create new ones often better than any individual known policy. In a 10x10 grid object-collection experiment, a GPE-GPI agent that learned only two policies (seek coffee, seek food) solved new tasks such as "seek coffee while avoiding food" without further training, using far less data than a model-free Q-learning agent.

## Practical use

Offers RL researchers a middle ground between model-free and model-based approaches for transfer learning, useful for fast adaptation to new preference/reward settings, and maps the research lineage of successor features and behaviour composition.

## Evidence and limitations

Main experiments used a simple grid environment, with prior papers covering 3D first-person environments and quadruped navigation; GPI performance depends on the coverage of known policies and is not guaranteed optimal; the blog notes the neuroscience evidence that humans follow a similar principle is preliminary.

[Source](https://deepmind.google/blog/fast-reinforcement-learning-through-the-composition-of-behaviours)
