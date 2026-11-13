# Superposition, Memorization, and Double Descent

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Training simple ReLU output-reconstruction models on limited data, the study found that under small-data conditions models store training samples in superposition, while with ample data they shift to representing generalizable features. The transition between the two strategies produces double descent, where test error rises then falls, observable across different hidden dimensions. Experiments also show more training epochs amplify the error peak, while higher weight decay may eliminate it.

## Practical use

Offers a visualizable mechanistic case for understanding memorization versus generalization, and encourages researchers to jointly examine data volume, model dimensionality, training duration, and regularization.

## Evidence and limitations

Conclusions come from highly sparse, normalized synthetic data and simplified models, with results sensitive to optimization settings; the authors explicitly did not show the explanation generalizes to real neural networks.

[Source](https://transformer-circuits.pub/2023/toy-double-descent/index.html)
