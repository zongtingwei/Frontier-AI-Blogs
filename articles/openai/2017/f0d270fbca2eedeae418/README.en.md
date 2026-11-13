# Block-sparse GPU kernels

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-12-06

The article introduces optimized GPU kernels for block-sparse weights, supporting fully connected and convolutional layers, which skip computation on zero blocks to enable wider or deeper networks under fixed parameter and compute budgets. OpenAI reported that a sparse LSTM with similar parameter counts improved text generation and sentiment classification, reducing IMDB document-level error from the prior best of 5.91% to 5.01%, and a modified PixelCNN++ lowered bits per dimension on CIFAR-10 from 2.92 to 2.90. It also proposes follow-up directions such as pruning for speedup and learning sparse structure.

## Practical use

Offers implementation ideas and experimental cases for sparse architecture design, especially for studying relationships between network width, connectivity, and compute efficiency under a fixed parameter budget.

## Evidence and limitations

Speed comparisons are based on specified Titan X Pascal, CUDA 8, batch, and sparsity configurations and cannot be generalized to all hardware or end-to-end tasks; the image experiments changed network depth as well, and the authors explicitly call the initial results promising but not definitive.

[Source](https://openai.com/index/block-sparse-gpu-kernels)
