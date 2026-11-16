# Gemma Scope: An Open Suite of Sparse Autoencoders for Gemma 2

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-31

The blog announces Gemma Scope, an open suite of sparse autoencoders (SAEs) trained at every layer and sublayer output of Gemma 2 2B and 9B, totaling over 400 SAEs with more than 30 million learned features for mechanistic interpretability research. It uses the new JumpReLU SAE architecture to reduce reconstruction error; training consumed roughly 15% of Gemma 2 9B's training compute and saved about 20 PiB of activations. The company also open-sourced Mishax, a tool enabling much of the interpretability work.

## Practical use

Interpretability researchers can use the freely available SAE weights and the Neuronpedia interactive demo to study how features evolve and compose across Gemma 2 layers, or extend work on circuit analysis, hallucinations, and jailbreaks.

## Evidence and limitations

Features are discovered automatically and their meanings require manual interpretation from activation examples, with substantial feature overlap likely; the blog provides no validated downstream application results.

[Source](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models)
