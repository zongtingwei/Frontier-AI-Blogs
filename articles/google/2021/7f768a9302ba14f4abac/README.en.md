# Pathways: A Next-Generation AI Architecture Combining Multitasking, Multimodality and Sparse Activation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-28

The blog introduced the Pathways architecture that Google was developing at the time, aiming to let a single model reuse and combine existing skills across many tasks while understanding visual, audio, language and more abstract data. Its design emphasized dynamically activating relevant parts of the network for each task to expand capabilities and reduce computational energy use; Google cited GShard and Switch Transformer as maintaining the accuracy of dense models while consuming less than one-tenth of the energy expected for similarly sized dense models.

## Practical use

Useful for organizing three directions in general-purpose model design: knowledge transfer across tasks, shared concepts across modalities, and computational cost control through sparse routing.

## Evidence and limitations

The combined capabilities of Pathways were primarily an architectural vision, with no evaluation of a complete system provided in the article. The energy figures were official claims about two existing models and should not be treated as measured results for Pathways.

[Source](https://blog.google/innovation-and-ai/products/introducing-pathways-next-generation-ai-architecture)
