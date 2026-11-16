# Genie 2: A Large-Scale Foundation World Model

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-04

The blog introduces Genie 2, an autoregressive latent diffusion world model trained on a large video dataset that can generate playable, action-controllable 3D environments from a single image prompt (e.g., an Imagen 3 image or a real photo), played via keyboard and mouse. The model shows emergent capabilities including action control, counterfactual trajectory generation, long-horizon memory of off-screen content, object interactions, character animation, NPC modeling, physics and lighting effects, maintaining consistent worlds for up to a minute, with most examples lasting 10-20 seconds. It also enables rapid prototyping of environments and evaluation of the SIMA agent on unseen generated worlds.

## Practical use

Understand the technical architecture of foundation world models (autoencoder, causally masked transformer dynamics model, classifier-free guidance), Genie 2's capabilities and constraints (consistency duration, quality-vs-realtime tradeoff), and how to use it for generating training/evaluation environments and testing agents like SIMA.

## Evidence and limitations

The research is early-stage, with the blog acknowledging substantial room for improvement in both agent and environment generation; most examples maintain consistency for only 10-20 seconds; the distilled real-time version has reduced quality; the demos are qualitative without systematic benchmark numbers.

[Source](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model)
