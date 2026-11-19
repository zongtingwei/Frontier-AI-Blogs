---
article_id: 83142bc47053947ac4c1
source_content_hash: cdbc0be53f07d941691ad70986b90d87794e96f2b41c5ffff48ed5cf61daa17f
source_summary_hash: 8820036d2982c43cb2625b8933e2b6772ee50ec7e51419beb8d6a9210687f8fb
generated_at: '2026-11-19T05:33:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Scott Reed 1 Aäron van den Oord 1 Nal Kalchbrenner 1 Sergio Gómez
  Colmenarejo 1 Ziyu Wang 1
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:18+00:00'
  input_hash: 8df96a05fb495a4a4c4c9d4553c637f601c2abea9573e59a1d3c630ee478185e
---

# Parallel Multiscale Autoregressive Density Estimation

This DeepMind technical report introduces Parallel Multiscale PixelCNN, a parallelized PixelCNN that groups pixels into 2×2 blocks organized by corner points, keeping autoregressive structure between groups while modeling pixels within a group as conditionally independent given a lower-resolution image and context. A coarse-to-fine multi-scale upsampling network (ResNet encoding plus optional shallow PixelCNN, in type-A and type-B variants) reduces sampling complexity from O(N) to O(log N), and the video O(T) version needs only a constant number of network evaluations per frame. Evaluations cover class-conditional ImageNet generation (negative log-likelihoods of 3.95/3.70/3.55 bits per sub-pixel at 32/64/128 resolution), text- and structure-conditional generation on CUB/MPII/MS-COCO (e.g., CUB 2.98 vs PixelCNN's 2.92), action-conditioned video generation on Robot Pushing, and super-resolution from 8×8 to 512×512, with roughly 100× sampling speedup for 32×32 images versus O(N) PixelCNN and about 5000× speedup for the 64×64 O(T) VPN.

## Practical use

The report shows how to parallelize autoregressive image model sampling by cutting weak pixel dependencies and using multi-scale grouping, serving as an architectural reference for fast high-resolution generative models, conditional image synthesis (text, keypoints, segmentation), and video prediction. Its likelihood and sampling-time tables provide baselines for comparing fast generative density models.

## Evidence and limitations

This is a 2017 DeepMind technical report based on period hardware (Nvidia Quadro M4000) and implementations, so numbers do not reflect later techniques or current availability. The multi-scale model's likelihood slightly trails original PixelCNN (CUB 2.98 vs 2.92, MS-COCO 3.16 vs 3.08); the O(T log N) VPN degraded on test sets due to overfitting to training arms and camera configurations; ImageNet sample quality is limited by a single network allocating capacity across 1000 classes; and likelihood figures depend on pixel quantization and resolution settings, limiting comparability across implementations.

[Source](https://arxiv.org/pdf/1703.03664)
