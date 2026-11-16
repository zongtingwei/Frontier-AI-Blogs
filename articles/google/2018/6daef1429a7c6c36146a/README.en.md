# Neural Discrete Representation Learning (VQ-VAE Technical Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d62036803c190a82718b718f59a87adb2be8b586e4887a394ad0cef15c56301e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-05-30

The report proposes VQ-VAE, combining a VAE with vector quantization: encoder outputs are mapped via nearest-neighbor lookup to a K×D discrete embedding table, the quantization is trained with straight-through gradient estimation, and the loss consists of a reconstruction term, a codebook l2 update term, and a commitment term (β=0.25, robust over 0.1–2.0 in experiments). The prior is kept uniform during training and an autoregressive prior is fitted afterward (PixelCNN for images, WaveNet for audio). On CIFAR10, VQ-VAE reaches 4.67 bits/dim, close to the 4.51 bits/dim of a continuous-latent VAE (both likelihood lower bounds), beating VIMCO's 5.14. Applications include compressing ImageNet 128×128×3 images to a 32×32×1 discrete space (K=512, ~42.6x compression) with reconstructions close to the originals; on VCTK speech from 109 speakers, a 64x-compressed latent retains only speech content, enabling voice conversion; the 128-dim discrete codes match 41 phoneme labels with 49.3% accuracy (7.2% for a random latent), suggesting unsupervised learning of near-phonetic speech descriptors; it can also generate action-conditioned video sequences, and shows no posterior collapse in a two-stage setup with a strong decoder.

## Practical use

Useful for understanding the original design and training details of discrete-latent generative models (loss composition, gradient estimation, EMA codebook updates), for reproducing VQ-VAE, designing discrete bottlenecks, or establishing baselines for image/audio/video generation research.

## Evidence and limitations

All reported likelihoods are lower bounds; the 49.3% unsupervised phoneme correspondence is only a comparison against human-annotated phoneme sequences, not speech recognition performance. Voice conversion and video generation results come from the 2017 report's experimental settings and serve as reference rather than productized validation; the prior and VQ-VAE were not jointly trained, which the authors list as future work.

[Source](https://arxiv.org/pdf/1711.00937)
