# Circuits Updates – October 2026

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Anthropic's interpretability team's monthly update introduces J++ lens, an improvement over J-lens. The method clusters activations layer by layer, fits a separate Jacobian to each cluster, and combines them with learned weights to discard clusters producing noisy readouts; it also incorporates R-lens's layer-wise relevance propagation backpropagation and post-hoc filtering of pseudo-readout tokens. The output remains a single linear map per layer that can directly replace J-lens. The blog states that in its evaluations, J++ lens more reliably presents the intermediate latent variables a model uses in its reasoning than J-lens or R-lens, and code, lenses, and an interactive Neuronpedia demo have been released.

## Practical use

Interpretability researchers can use the cluster-Jacobian and learned-weight-combination improvements as a reference, and directly try the released code, model lenses, and online demo to reproduce or compare experiments as a J-lens replacement.

## Evidence and limitations

The update explicitly states the work is preliminary experimentation, not a mature paper; the improvement claims rest only on the team's own reported evaluations with no independent verification, and the released code and demo reflect only their state at publication.

[Source](https://transformer-circuits.pub/2026/october-update/index.html)
