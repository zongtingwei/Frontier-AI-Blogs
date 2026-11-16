# Gemini Omni 1.1 Flash Released: Scene Extension, First/Last Frame Control, and 4K Output

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-27

The blog introduces new controls for the Gemini Omni 1.1 Flash generative video model: scene extension analyzes up to 10 seconds of prior context (previous models referenced only the final second), extending in 10-second increments up to 40 seconds cumulative; first and last frames can be specified to generate transitions; 360p draft generation is up to 60% faster at about a third of the cost versus standard 720p (official throughput comparison); outputs reach 1080p/4K; multimodal input can reference up to three seconds of video for character consistency. Customers Adobe, Figma Weave, GMI Cloud, and Runway use the model via the Agent Platform API.

## Practical use

Developers can design long-narrative video workflows: draft cheaply in 360p, then use first/last frame control and 4K upscaling for final output; official docs and cookbook provide integration examples.

## Evidence and limitations

Speed and cost figures use the official throughput comparison; customer quotes are vendor self-reports; pricing follows the blog's table and availability evolves with rollout.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash)
