# Privileged bases in the transformer residual stream

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-16

This piece discusses why coordinate directions in the transformer residual stream carry special significance in practice, even though theory suggests they should be no different from random directions. The research tentatively attributes this basis alignment to the per-dimension normalization in the Adam optimizer, and reports ruling out layer normalization and finite-precision floating-point computation as alternative sources.

## Practical use

Provides an optimizer-level reference hypothesis for studying residual stream representation and coordinate alignment, and highlights distinguishing architectural properties from training-process effects.

## Evidence and limitations

The input is only an abstract, without experimental setup or quantitative results; the attribution to Adam is explicitly stated as tentative.

[Source](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)
