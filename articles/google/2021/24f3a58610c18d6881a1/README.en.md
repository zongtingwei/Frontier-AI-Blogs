# Data, Architecture, or Losses: What Contributes Most to Multimodal Transformer Success?

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-02-02

This blog describes a systematic analysis of multimodal transformer pretraining, examining the contributions of attention mechanisms, losses, and pretraining data. It finds that multimodal attention, where language and image transformers attend to each other, is crucial—even more important than greater depth or parameter count—and that the masked region modeling loss is not necessary. Dataset noise level and language similarity to the evaluation task predict performance better than dataset size.

## Practical use

Helps researchers decide whether to invest in architecture (multimodal attention) or data curation when designing multimodal models, and highlights that current image losses may not fully exploit the image modality.

## Evidence and limitations

Conclusions are based on the models of the time (e.g., UNITER, CLIP) and dataset analyses; they are correlational observations rather than causal proofs, and the noise-performance relationship requires validation on specific tasks.

[Source](https://deepmind.google/blog/data-architecture-or-losses-what-contributes-most-to-multimodal-transformer-success)
