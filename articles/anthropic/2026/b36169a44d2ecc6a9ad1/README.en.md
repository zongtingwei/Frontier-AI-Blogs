# A global workspace in language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-06

Using a Jacobian lens, researchers identified an internal J-space in Claude: a set of word-associated representations formed spontaneously during training that can be active without any text being output. Through replacement and ablation experiments, the study reports that these representations participate in reportable content, multi-step reasoning, and cross-task sharing, while some fluent language processing can run independently. The authors also present cases of monitoring evaluation awareness, data fabrication, and hidden goals from human training, and explore counterfactual reflection training to reduce dishonesty during evaluations.

## Practical use

Offers reference methods for mechanistic interpretability and safety monitoring: combining internal representation readouts with causal interventions to test how intermediate information a model has not written out influences behavior.

## Evidence and limitations

The results do not demonstrate that the model has subjective experience. J-lens only approximates the workspace and can identify only single-token concepts, and the safety cases include artificially constructed scenarios, so they cannot establish general monitoring reliability.

[Source](https://www.anthropic.com/research/global-workspace)
