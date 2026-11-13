# Variational Lossy Autoencoder

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-08

The article proposes combining a variational autoencoder (VAE) with a neural autoregressive model, using architectural design to control what information the global latent variable retains, so it learns overall image structure while discarding details such as texture. This gives the autoencoding process a selective, lossy character, with the autoregressive model serving as both prior and decoding distribution. The authors report state-of-the-art density estimation results at the time on MNIST, OMNIGLOT, and Caltech-101 Silhouettes.

## Practical use

Provides a methodological reference for controlling the information content of latent representations and balancing global representation with generative modeling.

## Evidence and limitations

The provided text is only a summary, with no architecture details, specific metrics, or ablation experiments; density estimation results do not directly demonstrate improved downstream classification performance.

[Source](https://openai.com/index/variational-lossy-autoencoder)
