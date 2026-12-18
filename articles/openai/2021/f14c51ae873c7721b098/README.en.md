# DALL·E: Creating Images from Text

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-05

This blog introduces DALL·E, a 12-billion-parameter version of GPT-3 trained on text-image pairs to generate images from natural language descriptions. It models text and images as a single token stream autoregressively, demonstrating abilities such as controlling object attributes and spatial relationships, adjusting viewpoint and 3D style, rendering text, combining unrelated concepts, and zero-shot visual reasoning. The blog notes that success rates drop markedly as the number of objects increases, and the model is sensitive to phrasing changes.

## Practical use

Useful for understanding the architecture of early text-to-image models (decoder-only transformer, discrete VAE compression, CLIP reranking) and their capability limits, including the showcased examples and evaluation approach.

## Evidence and limitations

This is an introductory page with no quantitative evaluation; the displayed examples were reranked by CLIP, taking the top 32 out of 512 samples, and the blog acknowledges sharply declining success rates in multi-object scenes. It offers no statement on whether the model was publicly available at the time.

[Source](https://openai.com/index/dall-e)
