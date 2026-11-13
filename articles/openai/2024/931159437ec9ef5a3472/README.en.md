# Expanding on how Voice Engine works and our safety research

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-07

The article explains how Voice Engine generates audio closely matching a speaker's style from text and roughly 15 seconds of voice sample, using diffusion denoising without fine-tuning the model for individuals. OpenAI reviews its internal testing, preset-voice products, and trusted-partner trials, and describes safeguards including explicit consent from original speakers, disclosure of synthetic voices, watermarking, and active monitoring; at the time, custom voice creation was not broadly available.

## Practical use

Helps clarify the difference between short-sample voice generation and speaker-specific fine-tuning, and offers a reference for designing consent, labeling, and staged rollout in voice products.

## Evidence and limitations

No quantitative test results on audio quality, speaker similarity, or anti-abuse measures are provided. GPT-4o's audio capabilities and risks are discussed separately in the article and cannot be directly equated with Voice Engine.

[Source](https://openai.com/index/expanding-on-how-voice-engine-works-and-our-safety-research)
