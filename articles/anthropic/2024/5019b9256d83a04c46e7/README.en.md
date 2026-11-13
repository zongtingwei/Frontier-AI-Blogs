# Mapping the Mind of a Large Language Model

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-21

Anthropic reports using dictionary learning to extract millions of features from the middle layer of Claude 3 Sonnet, covering entities, abstract concepts, and safety-related behaviors, some of which respond across languages and images. By amplifying features such as the Golden Gate Bridge, scam emails, and sycophancy, the researchers observed corresponding output changes, showing these features are not merely correlated with input concepts but causally influence model behavior in experiments.

## Practical use

Offers examples for understanding superposition, feature similarity, and activation steering, and serves as a research reference for monitoring dangerous behaviors and analyzing safety training effects.

## Evidence and limitations

The features found cover only part of the concept space, full extraction is computationally expensive, and the underlying circuits are not yet understood. The existence of a dangerous-content feature does not mean the model would usually enact that behavior, and actual safety benefits remain unverified.

[Source](https://www.anthropic.com/research/mapping-mind-language-model)
