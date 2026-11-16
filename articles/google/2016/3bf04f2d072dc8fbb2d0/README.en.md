# WaveNet Directly Models Raw Audio Waveforms

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-09-08

The blog introduces WaveNet, which autoregressively generates raw waveforms one sample at a time and uses dilated convolutions to expand its receptive field exponentially with depth. Linguistic and phonetic features condition speech content, while speaker identity conditions the voice. In blind Mean Opinion Score testing on Google's TTS data, using more than 500 ratings across 100 test sentences, the official report says WaveNet narrowed the gap between the best existing systems and human speech by over 50% for both US English and Mandarin Chinese. It also demonstrated multiple voices and unconditional classical piano generation.

## Practical use

It is useful for understanding raw-waveform generation, conditional speech synthesis, dilated convolutions, subjective TTS evaluation, and multi-speaker modeling.

## Evidence and limitations

Results are limited to the datasets, languages, and subjective listening tests used at the time. Sample-by-sample generation is computationally expensive; without text conditioning it babbles invented word-like sounds, and the music samples do not establish controllable composition.

[Source](https://deepmind.google/blog/wavenet-a-generative-model-for-raw-audio)
