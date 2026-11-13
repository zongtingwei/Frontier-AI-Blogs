# Hierarchical text-conditional image generation with CLIP latents

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-13

The research proposes a two-stage image generation model: text is first mapped to a CLIP image embedding, then a diffusion decoder conditioned on that embedding generates the image. The authors report that explicitly generating image representations improves diversity with minimal loss in photorealism and caption similarity, and that the approach supports semantically and stylistically preserved image variations plus zero-shot text-guided editing; in prior-model comparisons, the diffusion prior was more compute-efficient and produced better sample quality than an autoregressive one.

## Practical use

A reference for understanding hierarchical designs linking text, image representations, and image generation, and for analyzing trade-offs between diversity and content preservation.

## Evidence and limitations

The abstract gives no concrete benchmark numbers, datasets, or failure cases; the prior-model comparison is limited to the experiments in the paper and cannot be generalized to all generation tasks.

[Source](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents)
