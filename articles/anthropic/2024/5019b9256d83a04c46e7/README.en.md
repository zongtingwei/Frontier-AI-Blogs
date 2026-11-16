# Mapping Claude 3 Sonnet’s internal concepts with interpretable features

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-21

Anthropic reports scaling dictionary learning to Claude 3.0 Sonnet and extracting millions of interpretable features from its middle layer, covering entities, abstract concepts, and safety-related behaviors, with some features activating across languages and images. Measuring distances between features using neuron activation patterns revealed some semantic relationships among nearby features. In experiments, artificially amplifying features related to the Golden Gate Bridge, scam emails, or sycophancy changed the model’s responses, providing causal evidence that these features help shape behavior.

## Practical use

The work offers methods for studying internal concept representations and analyzing behavior through feature interventions. It also suggests research directions for using safety-related features to monitor deception, reduce bias, and inspect risks remaining after training.

## Evidence and limitations

The extracted features cover only a small fraction of the concepts the model has learned, complete extraction with current methods would be prohibitively expensive, and identifying features does not yet explain the computational circuits they participate in. Behavior under artificial intervention does not represent how the model would normally respond, and whether these methods can improve safety in practice remains unverified.

[Source](https://www.anthropic.com/research/mapping-mind-language-model)
