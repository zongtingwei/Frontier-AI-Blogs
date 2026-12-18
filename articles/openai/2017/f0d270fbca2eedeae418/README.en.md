# Block-sparse GPU kernels

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-12-06

OpenAI released high-performance GPU kernels for block-sparse weight networks, supporting fully connected and convolutional layers (sparsity only on input/output feature dimensions), optimized for 8x8, 16x16, and 32x32 block sizes, with compute and storage cost proportional to the number of nonzero blocks. The authors report that on an NVIDIA Titan X Pascal with CUDA 8, 12288 hidden units, 32x32 blocks, and minibatch 32, the kernels achieve orders-of-magnitude speedups over cuBLAS and are faster than cuSPARSE. They used them to build small-world-connected LSTMs with nearly 20,000 hidden units (about 5x wider than a comparable dense parameter budget): IMDB document-level sentiment classification error dropped from 5.91% to 5.01%, character-level language modeling improved from 1.059 to 1.048 bits-per-character (~100M parameters), and PixelCNN++ with sparse convolutions improved CIFAR-10 from 2.92 to 2.90 bits-per-dimension.

## Practical use

Explains the GPU implementation approach for block-sparse linear algebra, the relationship between sparsity and speedup, and provides concrete experimental numbers for small-world sparse connections in wide LSTMs, sentiment representation learning, and image generative modeling, serving as a reference for sparse architecture design.

## Evidence and limitations

These are initial results the authors explicitly call 'promising but not conclusive'; speedup figures depend on the specific GPU, CUDA version, and test configuration of the time. Suggested research directions such as post-training pruning and learning sparse structures are recommendations, not validated conclusions.

[Source](https://openai.com/index/block-sparse-gpu-kernels)
