# Seed Diffusion Preview: A Discrete Diffusion Language Model for Code

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-31

The blog introduces ByteDance Seed's experimental Seed Diffusion Preview, which tests discrete diffusion on structured code generation using two-stage mask/edit training, constrained-order learning, on-policy parallel decoding, block-wise sampling, and KV caching. Official experiments report 2,146 tokens/s, 5.4 times the speed of similar-scale autoregressive models, with comparable quality on multiple code benchmarks; its CanItEdit pass@1 score was 54.3 versus 50.5 for autoregressive models.

## Practical use

It provides a reference for coordinating training, parallel decoding, and system optimization in diffusion language models, and for evaluating global correction in code editing.

## Evidence and limitations

These are official results for a preview model in the code domain, without validation of general natural-language capability or broader deployment. Speed depends on training, block-wise inference, and an internal optimized system, so it cannot be directly extrapolated to other hardware or workloads.

[Source](https://seed.bytedance.com/en/blog/seed-research-seed-diffusion-preview-released-a-diffusion-language-model-delivering-breakthrough-2-146-tokens-s-inference-speed)
