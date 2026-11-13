# Glow: Better reversible generative models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-09

The article introduces the flow-based generative model Glow, which replaces fixed channel permutations with invertible 1x1 convolutions and supports larger-scale training through a simplified architecture and activation normalization. The model enables exact latent inference and log-likelihood computation, demonstrating high-resolution face generation, interpolation, and manipulation of inputs using few attribute labels. The authors report generating a 256x256 image takes about 130 ms on an NVIDIA 1080 Ti, with code and an online demo released.

## Practical use

Well suited for learning invertible convolutions, coupling layers, and latent-space editing, and for weighing trade-offs between exact inference, efficient sampling, and model scale.

## Evidence and limitations

Improvements over RealNVP do not cover all benchmarks in the table, with CIFAR-10 as an exception. The article also acknowledges likelihood performance still trails some other models, and the face model, roughly 200M parameters and 600 convolution layers, is costly to train.

[Source](https://openai.com/index/glow)
