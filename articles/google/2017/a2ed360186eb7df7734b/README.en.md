# Updated WaveNet powers Google Assistant speech synthesis

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-04

DeepMind upgraded WaveNet from a computationally expensive research prototype generating raw audio waveforms into a model then used for US English and Japanese Google Assistant voices across platforms, running on Google's latest TPU cloud infrastructure. The new model was 1,000 times faster, generating one second of speech in 50 milliseconds, while increasing sampling from 16,000 to 24,000 samples per second and sample resolution from 8 to 16 bits. US English voice I received a MOS of 4.347 versus 4.667 for human speech, and multi-voice training enabled nuanced output voices with limited target-voice data.

## Practical use

It offers concrete engineering reference points for comparing text-to-speech architectures, real-time deployment metrics, sampling precision, and multi-voice training strategies.

## Evidence and limitations

Speed, quality, and MOS results were reported by the team without detailed listener samples, experimental design, or statistical intervals. The new model's research paper was still forthcoming, and results should not be generalized to other languages or products.

[Source](https://deepmind.google/blog/wavenet-launches-in-the-google-assistant)
