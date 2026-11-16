# Perceiver AR: A General-Purpose, Long-Context Autoregressive Generation Architecture

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-07-16

The blog introduces Perceiver AR, an autoregressive architecture supporting long contexts. It maps the input sequence to a latent space aligned one-by-one with target tokens via cross-attention, with masking to preserve autoregression, decoupling input length from model depth and attending to inputs up to roughly 50x longer than standard Transformers. On ImageNet 64x64, PG-19, and MAESTRO benchmarks, it reportedly achieved then state-of-the-art results; a 60-layer Perceiver AR with context 8192 outperformed a 42-layer Transformer-XL on a book-length generation task while running faster in wall-clock terms.

## Practical use

Useful for understanding how to extend autoregressive context length under limited compute; the decoupled design allows adapting compute budget at eval time and is insensitive to generation order, suiting multi-dimensional data like images and music.

## Evidence and limitations

Results are the blog's self-reported evaluations on TPUv3 hardware at the time, covering only image, language (PG-19), and music (MAESTRO) benchmarks; long-context benefits hold at around 1B parameters and do not necessarily extend to larger scales.

[Source](https://deepmind.google/blog/perceiver-ar-general-purpose-long-context-autoregressive-generation)
