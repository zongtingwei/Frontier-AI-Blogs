# Perceiver and Perceiver IO: General-purpose Architectures for Many Data Types

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-08-03

This blog introduces DeepMind's Perceiver, presented at ICML 2021, and its successor Perceiver IO. Built on Transformer attention, the architecture first encodes inputs into a small latent array, decoupling computation from input size, so it can handle images, point clouds, audio, video and their combinations; Perceiver IO further decodes from the latent array via attention, producing varied outputs for language, vision, multimodal tasks and StarCraft II, and achieves state-of-the-art results on optical flow estimation at the time.

## Practical use

Explains how a general attention architecture sidesteps standard Transformers' input-size limits; the code is open sourced on GitHub for researchers to reuse on multi-type input/output tasks.

## Evidence and limitations

Performance claims come from the papers and benchmarks available at publication time; Figure 3's optical flow results are official illustrations, and exact benchmark numbers require the original papers.

[Source](https://deepmind.google/blog/building-architectures-that-can-handle-the-worlds-data)
