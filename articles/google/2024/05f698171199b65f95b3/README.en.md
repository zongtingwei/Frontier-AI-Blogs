# Advances in Long-Form Multi-Speaker Speech Generation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-30

After reviewing SoundStream, AudioLM, and SoundStorm, the blog introduces its then-latest model: given a dialogue script and speaker-turn markers, it could generate two minutes of dialogue in under three seconds on one TPU v5e in a single inference pass, more than 40 times faster than real time. A new codec compressed audio to as little as 600 bits per second, while hierarchical acoustic tokens and a specialized Transformer handled sequences exceeding 5,000 tokens. Training used hundreds of thousands of hours of speech followed by fine-tuning on a smaller, high-quality dialogue dataset, and SynthID watermarked non-transient generated audio.

## Practical use

It provides a technical reference for long-audio codecs, long-sequence modeling, speaker switching, and watermarking, connected to the then-current NotebookLM Audio Overviews and Illuminate use cases.

## Evidence and limitations

The speed result is an official measurement on a specific TPU, and generation requires an existing script and turn markers; no independent naturalness or consistency evaluation is supplied. Fluency, acoustic quality, fine-grained prosody control, and video integration remained future work.

[Source](https://deepmind.google/blog/pushing-the-frontiers-of-audio-generation)
