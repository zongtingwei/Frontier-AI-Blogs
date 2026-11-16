# V2A Generates Synchronized Soundtracks from Video Pixels and Text

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-17

V2A compressed and encoded video, then used a diffusion model to iteratively generate audio from noise, guided by visual input and optional text prompts. Sound descriptions and dialogue transcripts helped train audiovisual associations, while positive and negative prompts steered output without manual audiovisual alignment. The blog demonstrated V2A paired with Veo for scores, effects, and dialogue, and incorporated SynthID into all generated content.

## Practical use

It supports rapid experimentation with multiple synchronized soundtracks for silent generated videos, archival footage, and silent films, and documents a research pipeline from pixel encoding and diffusion to waveform decoding.

## Evidence and limitations

Audio quality depended on input-video quality, and out-of-distribution artifacts could degrade it. Lip synchronization could fail when the video model did not generate mouth movements from the transcript. V2A remained research and required rigorous safety assessment before wider public access.

[Source](https://deepmind.google/blog/generating-audio-for-video)
