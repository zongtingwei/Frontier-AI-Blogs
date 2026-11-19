# Parallel Multiscale Autoregressive Density Estimation

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/26d17587fa382262cc26416f4768f7752045b76f489d17d9f5ce1307fd6c8e5e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-03-10

This DeepMind technical report introduces Parallel Multiscale PixelCNN, a parallelized PixelCNN that groups pixels into 2×2 blocks organized by corner points, keeping autoregressive structure between groups while modeling pixels within a group as conditionally independent given a lower-resolution image and context. A coarse-to-fine multi-scale upsampling network (ResNet encoding plus optional shallow PixelCNN, in type-A and type-B variants) reduces sampling complexity from O(N) to O(log N), and the video O(T) version needs only a constant number of network evaluations per frame. Evaluations cover class-conditional ImageNet generation (negative log-likelihoods of 3.95/3.70/3.55 bits per sub-pixel at 32/64/128 resolution), text- and structure-conditional generation on CUB/MPII/MS-COCO (e.g., CUB 2.98 vs PixelCNN's 2.92), action-conditioned video generation on Robot Pushing, and super-resolution from 8×8 to 512×512, with roughly 100× sampling speedup for 32×32 images versus O(N) PixelCNN and about 5000× speedup for the 64×64 O(T) VPN.

## Practical use

The report shows how to parallelize autoregressive image model sampling by cutting weak pixel dependencies and using multi-scale grouping, serving as an architectural reference for fast high-resolution generative models, conditional image synthesis (text, keypoints, segmentation), and video prediction. Its likelihood and sampling-time tables provide baselines for comparing fast generative density models.

## Evidence and limitations

This is a 2017 DeepMind technical report based on period hardware (Nvidia Quadro M4000) and implementations, so numbers do not reflect later techniques or current availability. The multi-scale model's likelihood slightly trails original PixelCNN (CUB 2.98 vs 2.92, MS-COCO 3.16 vs 3.08); the O(T log N) VPN degraded on test sets due to overfitting to training arms and camera configurations; ImageNet sample quality is limited by a single network allocating capacity across 1000 classes; and likelihood figures depend on pixel quantization and resolution settings, limiting comparability across implementations.

[Source](https://arxiv.org/pdf/1703.03664)
