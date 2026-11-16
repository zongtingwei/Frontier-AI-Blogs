# High-fidelity speech synthesis with WaveNet: probability density distillation for parallel generation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-11-22

The blog details Parallel WaveNet: the original WaveNet generated samples autoregressively, producing high quality but too slowly for production. The new 'probability density distillation' technique uses a fully-trained WaveNet as teacher to train a smaller, fully parallel 'student' dilated convolutional network that minimises the KL divergence between teacher and student output distributions, generating all samples at once, aided by perceptual, contrastive and power losses (without the latter the model whispers). The blog reports the parallel model is over 1000x faster than the original with MOS scores matching it (human speech scores about 4.667), and was then used for Google Assistant voices in US English and Japanese.

## Practical use

Explains the principle of generative model distillation (probability density distillation) and its auxiliary loss design, plus the engineering collaboration needed to move from research prototype to product; a useful reference for speech synthesis and model acceleration.

## Evidence and limitations

Speed and quality figures are from the official report; MOS is based on human listening tests. The Google Assistant deployment reflects the situation at publication and does not indicate current availability.

[Source](https://deepmind.google/blog/high-fidelity-speech-synthesis-with-wavenet)
