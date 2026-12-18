# Jukebox: A Neural Network That Generates Music as Raw Audio

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-04-30

The post introduces Jukebox, a neural network that generates music across genres and artist styles, including rudimentary singing, directly as raw audio. It uses a three-level VQ-VAE to compress 44kHz audio 8x, 32x, and 128x, then generates compressed codes with hierarchical prior models based on Sparse Transformers, conditioned on artist, genre, and lyrics. Training used 1.2 million songs (600,000 with English lyrics) with lyrics and metadata from LyricWiki.

## Practical use

Readers learn a technical approach to generating music in the raw audio domain, including VQ-VAE compression, random restarts to mitigate codebook collapse, spectral loss, and lyric alignment via linear alignment plus NUS AutoLyricsAlign for precise alignment—useful references for audio generation research. At the time, model weights, code, and a sample exploration tool were released.

## Evidence and limitations

Generated songs lack familiar overall musical structure such as repeated choruses, and the upsampling/downsampling introduces audible noise; autoregressive sampling is extremely slow, taking about 9 hours to render one minute of audio, ruling out interactive use. Training used only English lyrics and mostly Western music, and the 10 musicians giving feedback said the research could not yet be used directly in their creative workflows.

[Source](https://openai.com/index/jukebox)
