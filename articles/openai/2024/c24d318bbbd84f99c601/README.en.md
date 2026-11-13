# Consistency models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-20

The article introduces consistency models, which map noise directly to data, enabling one-step generation while also allowing multistep sampling to trade compute for quality, and support image inpainting, colorization, and super-resolution without task-specific training. The models can be distilled from pretrained diffusion models or trained standalone; the authors report one-step generation FID of 3.55 on CIFAR-10 and 6.20 on ImageNet 64x64, outperforming existing diffusion distillation methods at the time.

## Practical use

Provides an entry point for research on generative models with few sampling steps, and suggests comparing quality trade-offs across distillation training, standalone training, and multistep sampling.

## Evidence and limitations

The text is a research overview lacking full experimental configuration and reproduction details; FID results on image benchmarks cannot be directly generalized to all data modalities or editing tasks.

[Source](https://openai.com/index/consistency-models)
