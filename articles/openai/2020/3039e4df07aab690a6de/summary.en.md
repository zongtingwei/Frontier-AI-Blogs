---
article_id: 3039e4df07aab690a6de
source_content_hash: 9e6571ce0b88390fdc075b5636a0147581aff71409b7aa33307981bceab5bee7
source_summary_hash: fb2abf6091a8d0cb08c29ee67fb21739610310b64f5e028381a2837ae584613f
generated_at: '2026-12-18T02:48:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a neural net that generates music, including rudimentary singing, as
  raw audio in a variety of genres and artist styles
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:55+00:00'
  input_hash: e1cd4d7f1df4a1f68893ccba1af46597c3f3b0a2da9a4c19ac27b0212df3b391
---

# Jukebox: A Neural Network That Generates Music as Raw Audio

The post introduces Jukebox, a neural network that generates music across genres and artist styles, including rudimentary singing, directly as raw audio. It uses a three-level VQ-VAE to compress 44kHz audio 8x, 32x, and 128x, then generates compressed codes with hierarchical prior models based on Sparse Transformers, conditioned on artist, genre, and lyrics. Training used 1.2 million songs (600,000 with English lyrics) with lyrics and metadata from LyricWiki.

## Practical use

Readers learn a technical approach to generating music in the raw audio domain, including VQ-VAE compression, random restarts to mitigate codebook collapse, spectral loss, and lyric alignment via linear alignment plus NUS AutoLyricsAlign for precise alignment—useful references for audio generation research. At the time, model weights, code, and a sample exploration tool were released.

## Evidence and limitations

Generated songs lack familiar overall musical structure such as repeated choruses, and the upsampling/downsampling introduces audible noise; autoregressive sampling is extremely slow, taking about 9 hours to render one minute of audio, ruling out interactive use. Training used only English lyrics and mostly Western music, and the 10 musicians giving feedback said the research could not yet be used directly in their creative workflows.

[Source](https://openai.com/index/jukebox)
