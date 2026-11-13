# Point-E: A system for generating 3D point clouds from complex prompts

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-16

The research introduces Point-E's two-stage generation method: first, a text-to-image diffusion model produces a single synthetic view, then a second diffusion model conditioned on that image generates a 3D point cloud. The official report says it takes about one to two minutes on a single GPU, sampling one to two orders of magnitude faster than the then state-of-the-art, though sample quality still lags; the post also announces the release of pretrained point cloud models plus evaluation code and models.

## Practical use

Provides a technical reference for 3D prototyping where generation speed and compute cost matter, and offers model resources that can be used for reproduction and evaluation.

## Evidence and limitations

The original text explicitly acknowledges sample quality falls short of the then state-of-the-art; the page gives no specific hardware model, evaluation details, or success rates across different prompts.

[Source](https://openai.com/index/point-e)
