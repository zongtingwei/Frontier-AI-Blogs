# Circuits Updates - March 2024

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

A collection of preliminary interpretability research from Anthropic: in an 18-layer model, sparse autoencoder features from layer 9 were used to locate sport-category representations from a single athlete prompt, then trace attention heads extracting those attributes, generating hypotheses for circuit analysis. The team also revised earlier optimization guidance, noting that after other improvements and bug fixes, Ghost Grads, specific Adam parameters, and feature pruning no longer offered clear gains. The update also reviews Othello-GPT circuits, superposition computation, AtP* attribution patching, and post-ablation self-repair research.

## Practical use

Offers researchers an operational approach to starting circuit localization from SAE feature attribution, and a reminder to re-validate technique gains after optimization baselines change; discussion of gradient approximation miscalibration and post-ablation compensation helps cautious interpretation of component importance.

## Evidence and limitations

The authors explicitly frame the content as lab-notebook-style preliminary results rather than mature papers. The in-house circuit example is limited to a specific model and prompt, optimization conclusions depend on the training configuration of the time, and theoretical constructs, approximations, and observations from external work cannot be directly generalized to all models.

[Source](https://transformer-circuits.pub/2024/march-update/index.html)
