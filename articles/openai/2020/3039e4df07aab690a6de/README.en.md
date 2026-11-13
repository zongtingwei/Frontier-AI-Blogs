# Jukebox: Generating Music with Rudimentary Singing

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-04-30

Jukebox generates raw music audio, including rudimentary singing, conditioned on genre, artist, and lyrics. The model compresses audio with a three-level VQ-VAE, then autoregressively generates discrete codes and restores quality level by level, trained on 1.2 million songs. Weights, code, and a sample browsing tool were released at the time, while the authors noted outputs lack larger structure such as repeated choruses despite local coherence.

## Practical use

A concrete research case for hierarchical compressed generation of long audio, lyrics-audio alignment, and conditional control.

## Evidence and limitations

Outputs contain audible noise and full generation of one minute of audio takes about nine hours, unsuitable for interactive use at the time; training emphasized English lyrics and Western music, and interviewed musicians did not consider it immediately usable in their workflows.

[Source](https://openai.com/index/jukebox)
