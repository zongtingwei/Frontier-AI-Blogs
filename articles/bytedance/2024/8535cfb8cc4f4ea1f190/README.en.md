# ARM: Autoregressive Pretraining with Mamba in Vision (Technical Report)

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/464b6d10cf20d9ac085d27a048caee9e400f81842ab0bc1618dca77682384438.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-06-11

ARM is an autoregressive pretraining method for vision Mamba models. It groups adjacent 16×16 patches into larger prediction clusters (ablations show 64×64 clusters, i.e., 9 prediction units, work best), maps 2D images to 1D sequences in row-major order, and introduces MambaMLP: a unidirectional single-scan Mamba layer during pretraining that switches to 4 scans for bidirectional modeling at fine-tuning, with SwiGLU MLPs. After ImageNet-1K pretraining (1600 epochs for ARM-B/L, 800 for ARM-H, 192×192 input), ARM-B reaches 83.2% ImageNet Top-1 (2.0% above its supervised counterpart), ARM-L 84.5%, ARM-H 85.0% (85.5% with 384×384 fine-tuning), while supervised Vim-H collapses at huge scale. ARM-B pretraining takes ~34 hours on 8×A5000, about half of MAE; out-of-distribution gains over supervised Vim on ImageNet-A/R/Sketch range from 1.8% to 7.4%. Ablations show randomizing prediction order hurts (82.5%→81.5%), and normalized pixels with MSE loss beat dVAE tokens and unnormalized pixels.

## Practical use

Useful for learning how to do autoregressive visual pretraining on Mamba/SSM architectures, with concrete ablation findings on prediction-unit granularity, scan order, and decoder design, plus the MambaMLP vs. Vim-block differences between pretraining and fine-tuning; code at github.com/OliverRensu/ARM.

## Evidence and limitations

Results mostly cover ImageNet-1K classification and its out-of-distribution variants, not detection or segmentation; efficiency numbers depend on specific hardware (8×A5000). The report is a preprint (under review) without peer review, and ARM-B at 224×224 still trails hybrid VMamba-B (83.2% vs 83.9%).

[Source](https://arxiv.org/pdf/2406.07537)
