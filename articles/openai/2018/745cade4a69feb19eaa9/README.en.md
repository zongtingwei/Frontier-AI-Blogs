# Glow: Better reversible generative models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-07-09

The blog introduces Glow, a reversible (flow-based) generative model extending NICE and RealNVP. Its key improvement is replacing fixed permutations with learnable invertible 1x1 convolutions, plus removing checkerboard masking layers and replacing batch normalization with activation normalization to simplify the architecture. On bits per dimension over CIFAR-10, ImageNet 32x32/64x64, and LSUN, Glow outperforms the previous best flow model RealNVP on all benchmarks except CIFAR-10; the model generates 256x256 samples in roughly 130ms on an NVIDIA 1080 Ti, and its latent space supports face interpolation and attribute manipulation, the latter requiring only a small amount of labeled data and no labels during training.

## Practical use

Useful for understanding flow-based generative models' advantages over GANs, VAEs, and autoregressive models (exact latent inference, exact log-likelihood, efficient parallel sampling and inference), as well as implementation details such as invertible 1x1 convolutions and their LU-decomposition form. Code and an online visualization tool were released at the time, making it suitable for implementing and reproducing flow models.

## Evidence and limitations

Results reflect blog-era evaluations; cited third-party papers were not verified, and sample quality was obtained at reduced temperature (0.7). The model has roughly 200 million parameters and about 600 convolutional layers with high training cost (the demo model trained on 5 machines with 8 GPUs each); the blog itself notes autoregressive models and VAEs still beat flow models on log-likelihood, and the face generation experiments used unlabeled training plus a small set of labeled attribute vectors.

[Source](https://openai.com/index/glow)
