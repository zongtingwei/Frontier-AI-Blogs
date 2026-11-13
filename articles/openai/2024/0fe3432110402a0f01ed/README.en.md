# Video generation models as world simulators

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-02-15

This technical report introduces Sora, which unifies images and videos using spacetime latent patches and trains a diffusion Transformer jointly on data of varying durations, resolutions, and aspect ratios; OpenAI reports it can generate high-definition videos up to one minute long. The article shows text-, image-, and video-conditioned generation and editing, plus partial 3D consistency, object permanence, and simulated digital worlds. The authors propose that scaling video models may lead toward general-purpose simulators, while acknowledging clear deficiencies in basic physics, state changes, and long-video consistency.

## Practical use

Provides a technical overview of unified representations, variable-size training, and scaling behavior in video generation, and suggests directions for world-model research worth further validation.

## Evidence and limitations

The report relies mainly on qualitative examples and does not release full model or implementation details; visual coherence or partial simulation phenomena do not imply reliable mastery of physics, and the general-simulator claim remains a research hypothesis.

[Source](https://openai.com/index/video-generation-models-as-world-simulators)
