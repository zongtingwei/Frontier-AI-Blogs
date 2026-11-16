# AlphaTensor Discovers Matrix-Multiplication Algorithms with Reinforcement Learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-10-05

The blog introduces AlphaTensor, published in Nature, which turns the search for efficient matrix-multiplication algorithms into a single-player game that zeroes out a three-dimensional tensor and learns through reinforcement learning from scratch. It rediscovered Strassen's algorithm and improved on existing methods for many matrix sizes; in one example, multiplying 4×5 and 5×5 matrices required 76 multiplications rather than the then-best 80. When optimised for Nvidia V100 GPUs and Google TPU v2, its algorithms multiplied large matrices 10–20% faster than commonly used algorithms on the same hardware.

## Practical use

It demonstrates how provably correct algorithm discovery can be framed as reinforcement learning and informs complexity research, hardware-specific optimisation, and automated algorithm search for other fundamental computational tasks.

## Evidence and limitations

The speed results are limited to the tested matrices, algorithms, and two hardware types, and the 76-multiplication example does not represent every size; no general asymptotic-complexity answer is provided. Energy use, numerical stability, and applications to other computational tasks are future possibilities rather than demonstrated benefits.

[Source](https://deepmind.google/blog/discovering-novel-algorithms-with-alphatensor)
