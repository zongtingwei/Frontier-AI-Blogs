# Generative modeling with sparse transformers

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-23

The article introduces the Sparse Transformer, which uses sparse attention to reduce computational complexity from O(N²) to O(N√N), combined with backpropagation recomputation and training adjustments to handle longer sequences. Officially reported results on image and text density modeling show CIFAR-10 and ImageNet 64 outperforming the baselines listed in the paper's table, while Enwik8 matches the best value in that table. The work also demonstrates image completion and generation of roughly five seconds of raw audio, and releases related GPU kernels and example attention functions.

## Practical use

Offers design references for long-sequence models on attention sparsification, recomputation for memory savings, and structural inductive biases, and shows a generative modeling approach spanning multiple data types.

## Evidence and limitations

Density estimation metrics do not equal perceptual quality or general understanding ability; some unconditional samples still show anomalies, and the authors explicitly consider autoregressive generation of ultra-high-resolution images and video still impractical.

[Source](https://openai.com/index/sparse-transformer)
