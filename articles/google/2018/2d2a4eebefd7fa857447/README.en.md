# Learning to Navigate Cities Without a Map

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-29

The study uses first-person Google Street View photographs and deep reinforcement learning to train an agent to navigate city-scale environments in London, Paris, and New York using visual pixels and target latitude-longitude coordinates, without access to a map or GPS localization. Its network combines a convolutional vision module, a city-specific recurrent module that memorizes the environment and represents current and goal locations, and a reusable navigation-policy module. For transfer, the vision and policy networks are frozen while only a new city-specific pathway is trained, preserving previously learned knowledge.

## Practical use

The modular design offers a concrete reference for visual navigation, transfer across environments, and retaining prior knowledge without explicit mapping.

## Evidence and limitations

The work concerns navigation rather than driving, uses no traffic information or vehicle-control model, and does not demonstrate real-world robot deployment. The blog gives no quantitative success rates, and Street View actions are limited to rotating and moving to the next panorama.

[Source](https://deepmind.google/blog/learning-to-navigate-in-cities-without-a-map)
