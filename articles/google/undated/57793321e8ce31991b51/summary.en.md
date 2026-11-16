---
article_id: 57793321e8ce31991b51
source_content_hash: 60212de8140643df8db760353bb14a6de54e86b2eb7f4763fd7b66d3db3f2ba5
source_summary_hash: 008f9d29988cf6c733b15a5fe0fee319bce2c32b3724129a7ff73cfff6af6e84
generated_at: '2026-11-16T15:51:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: cross-attention module that maps a byte array (e.g. an
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: ff28c512d121216bcb419c6441f280eaa9305141dd1e773c18db87adcfe46313
---

# Perceiver: General Perception with Iterative Attention

Perceiver is a Transformer-based general perception architecture that uses asymmetric cross-attention to distill high-dimensional inputs (e.g., 50,176 image pixels) into a small latent bottleneck (e.g., 512 latent units), then applies deep Transformer self-attention in latent space. This reduces complexity from O(M^2) to O(MN+LN^2) and decouples network depth from input size; iterative cross-attention re-queries the raw input, and Fourier feature position encodings plus weight sharing (roughly 10x fewer parameters on ImageNet) round out the design. Results: ImageNet top-1 78.0% with Fourier feature inputs, matching ResNet-50 (77.6) and ViT-B/16 (77.9), and unchanged under permuted ImageNet where ViT and ResNet drop sharply; on AudioSet 38.4 mAP from raw audio and 43.5 mAP audio-video fusion (later tuned to 44.2), near the state of the art at the time; ModelNet40 point cloud classification 85.7%, better than general baselines but below specialized PointNet++ (91.9). The report also visualizes attention maps and discusses ablations in detail.

## Practical use

Useful for understanding how to handle large multimodal inputs (images, audio, video, point clouds) in one architecture: the cross-attention bottleneck complexity design, Fourier feature position encoding parameterization (band count and cutoff frequency independently controllable), weight sharing to mitigate overfitting, and ablations of cross-attention iteration count and arrangement. Hyperparameter settings and training protocol (LAMB optimizer, RandAugment) can be directly referenced.

## Evidence and limitations

Conclusions are limited to supervised classification on the tested datasets (ImageNet, AudioSet, ModelNet40), with no pretraining or generative tasks. ImageNet results depend on 2D structural priors from Fourier position encodings (70.9% with fully learned encodings, plus training instability at 8 cross-attention rounds); audio-video fusion still trails separate models with late fusion (46.2 mAP); the point cloud comparison is not fully fair since PointNet++-specific geometric features and augmentations were not used; AudioSet numbers were revised after an evaluation bug, so v1 figures are unreliable.

[Source](https://arxiv.org/pdf/2103.03206)
