# Perceiver: General Perception with Iterative Attention

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/edbfd63c8bac1fdb43e3bef2495fb12adc37880763f90151b6bb1f69c138a614.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Perceiver is a Transformer-based general perception architecture that uses asymmetric cross-attention to distill high-dimensional inputs (e.g., 50,176 image pixels) into a small latent bottleneck (e.g., 512 latent units), then applies deep Transformer self-attention in latent space. This reduces complexity from O(M^2) to O(MN+LN^2) and decouples network depth from input size; iterative cross-attention re-queries the raw input, and Fourier feature position encodings plus weight sharing (roughly 10x fewer parameters on ImageNet) round out the design. Results: ImageNet top-1 78.0% with Fourier feature inputs, matching ResNet-50 (77.6) and ViT-B/16 (77.9), and unchanged under permuted ImageNet where ViT and ResNet drop sharply; on AudioSet 38.4 mAP from raw audio and 43.5 mAP audio-video fusion (later tuned to 44.2), near the state of the art at the time; ModelNet40 point cloud classification 85.7%, better than general baselines but below specialized PointNet++ (91.9). The report also visualizes attention maps and discusses ablations in detail.

## Practical use

Useful for understanding how to handle large multimodal inputs (images, audio, video, point clouds) in one architecture: the cross-attention bottleneck complexity design, Fourier feature position encoding parameterization (band count and cutoff frequency independently controllable), weight sharing to mitigate overfitting, and ablations of cross-attention iteration count and arrangement. Hyperparameter settings and training protocol (LAMB optimizer, RandAugment) can be directly referenced.

## Evidence and limitations

Conclusions are limited to supervised classification on the tested datasets (ImageNet, AudioSet, ModelNet40), with no pretraining or generative tasks. ImageNet results depend on 2D structural priors from Fourier position encodings (70.9% with fully learned encodings, plus training instability at 8 cross-attention rounds); audio-video fusion still trails separate models with late fusion (46.2 mAP); the point cloud comparison is not fully fair since PointNet++-specific geometric features and augmentations were not used; AudioSet numbers were revised after an evaluation bug, so v1 figures are unreliable.

[Source](https://arxiv.org/pdf/2103.03206)
