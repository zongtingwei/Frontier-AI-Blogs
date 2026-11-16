# Video Pixel Networks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f7d97b4bede79ee3d409447cc36fe859b2011a331b00eb76c0355d93630fd3ce.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Google DeepMind's Video Pixel Networks (VPN) is a probabilistic generative model that models the discrete joint distribution of raw video pixel values, decomposing the video tensor into a four-dimensional dependency chain over time, space, and color. The architecture uses a resolution-preserving CNN encoder with Convolutional LSTM for temporal dependencies, plus a PixelCNN decoder with masked convolutions for spatial and color dependencies, outputting multinomial distributions over 256-level raw pixel intensities; it employs multiplicative units (MU), residual multiplicative blocks (RMB), and dilated convolutions in the encoder. On Moving MNIST, VPN achieves 87.6 nats/frame, near the computed lower bound of 86.3 and far better than the previous best of 179.8 and a baseline's 110.1; on Robotic Pushing, its best variant reduces negative log-likelihood by over 65% versus the baseline (0.62 vs. 2.06 nats/dimension on validation), with similar results on test sets containing unseen objects, suggesting generalization to new objects and action sequences. The baseline, modeling only temporal dependencies, produces blur and high-frequency noise artifacts, indicating the four-dimensional dependency structure is key to avoiding them.

## Practical use

Useful for video generation and prediction researchers seeking to understand how pixel-level autoregressive modeling avoids blur artifacts, and the roles of four-dimensional dependency decomposition, resolution-preserving networks, multiplicative units, and dilated convolutions. The report provides full implementation details (block counts, channels, optimizer, learning rate, training steps) and ablation comparisons on two benchmarks, enabling reproduction or quantitative comparison with later video prediction methods.

## Evidence and limitations

Results are limited to two relatively controlled benchmarks (64x64 Moving MNIST and Robotic Pushing); training and generation are costly, with about 10^5 sampling calls needed to generate one second of 64x64 video, and multiplicative units show no clear advantage over ReLU on Moving MNIST. The report is a 2016 arXiv technical report with small datasets and does not cover higher-resolution natural video or downstream task performance.

[Source](https://arxiv.org/pdf/1610.00527)
