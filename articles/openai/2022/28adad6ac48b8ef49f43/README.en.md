# Point-E: A System for Generating 3D Point Clouds from Complex Prompts

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-16

Point-E generates 3D point clouds from complex text prompts in two stages: a text-to-image diffusion model first produces a single synthetic view, and a second diffusion model conditioned on that image generates the 3D point cloud. According to the official report, it produces samples in 1-2 minutes on a single GPU, one to two orders of magnitude faster than the then state-of-the-art methods requiring multiple GPU-hours, though sample quality still lags. At the time, pretrained point cloud diffusion models along with evaluation code and models were released.

## Practical use

Useful for understanding a two-stage diffusion architecture for 3D generation that trades sample quality for sampling speed, suitable for quickly producing 3D point clouds or as a reference for such trade-off designs.

## Evidence and limitations

The official report states sample quality fell short of state-of-the-art methods at the time, and the page offers limited detail on the method, so the original paper and code repository should be consulted for implementation specifics.

[Source](https://openai.com/index/point-e)
