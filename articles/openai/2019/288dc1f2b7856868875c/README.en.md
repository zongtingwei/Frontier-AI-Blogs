# Generative Modeling with Sparse Transformers

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-23

The blog introduces the Sparse Transformer, which reduces self-attention from O(N²) to O(N√N) via sparse attention and lowers memory use by recomputing attention matrices from checkpoints during backpropagation, enabling modeling of previously intractable long sequences. It achieved then-leading density estimation results on CIFAR-10 (2.80 bits/dim), Enwik8 (0.99 bits/byte), and ImageNet 64x64 (3.44 bits/dim), generating image infilling, unconditional image samples, and roughly 5 seconds (65,000 length) of raw classical music audio. The authors also open-sourced block-sparse kernels for efficient blocked sparse operations on GPUs, along with example code.

## Practical use

Explains how sparse attention (strided and fixed two-dimensional factorization patterns) and checkpoint recomputation reduce memory, with open-source GPU kernels and example code for reproduction or applying sparse attention to one's own long-sequence tasks; benchmark comparison tables help evaluate density modeling methods of that time.

## Evidence and limitations

Results were benchmark reports as of the blog's publication, a technical record of that period; the model was trained with a maximum likelihood objective, and sampling without temperature adjustment may produce unrealistic samples. The blog notes that autoregressive generation remains impractical for very high-resolution images or video, and the sparse patterns were only an initial exploration.

[Source](https://openai.com/index/sparse-transformer)
