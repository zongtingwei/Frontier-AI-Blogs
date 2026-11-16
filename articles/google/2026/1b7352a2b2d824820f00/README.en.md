# Gemma 4 Multi-Token Prediction Drafters Accelerate Inference Through Speculative Decoding

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-05

The blog introduced multi-token prediction drafters for Gemma 4: a lightweight model predicted several tokens before the target model verified them in parallel, while the drafter reused the target model’s activations and KV cache to reduce redundant computation. Google reported up to a 3x speedup on the tested hardware and inference frameworks with no loss of output quality; specifically, the 26B mixture-of-experts model achieved up to approximately 2.2x acceleration on Apple Silicon when processing requests in batches of 4 to 8. The drafters were released at the time under Apache 2.0 for both workstation and edge models.

## Practical use

This offers a technical reference for reducing generation latency in local coding assistants, voice interfaces, or multi-step agents, with particular attention to matching drafters, inference frameworks, and batch sizes.

## Evidence and limitations

The maximum speedups came from official testing and depended on hardware, model, and batch configuration; they do not represent end-to-end acceleration for every request. The article did not fully enumerate test conditions or provide quantified battery-life improvements.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/multi-token-prediction-gemma-4)
