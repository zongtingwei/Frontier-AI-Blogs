# Simplifying, stabilizing, and scaling continuous-time consistency models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-23

The article introduces sCM, which simplifies the theoretical formulation of continuous-time consistency models and stabilizes training, scaling to 1.5 billion parameters on ImageNet 512×512. The authors report that two-step sampling achieves FID within 10% of the teacher diffusion model, with effective sampling compute under 10% of prior best methods. The largest model generates a single sample in 0.11 seconds on one A100, but still relies on initialization and distillation from a pretrained diffusion model.

## Practical use

Provides a reference for low-step image generation, distillation scaling laws, and the trade-off between quality and inference compute.

## Evidence and limitations

Results come mainly from specified image benchmarks and hardware conditions; similar FID does not guarantee equal perceptual quality, and audio and video applications remain future work.

[Source](https://openai.com/index/simplifying-stabilizing-and-scaling-continuous-time-consistency-models)
