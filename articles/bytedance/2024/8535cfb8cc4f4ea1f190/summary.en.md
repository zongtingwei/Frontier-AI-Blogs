---
article_id: 8535cfb8cc4f4ea1f190
source_content_hash: 55d72f9dbc5a3dc389f596b5b6d86fb106034790b4c6bea2fe4be106210bc75c
source_summary_hash: e871cc922aedd05b21b9bae690e922a02daaef49c617ffa431b6240b6fdeb360
generated_at: '2026-11-16T15:50:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "a base-size\n                                                  Mamba\
  \ attains 83.2% ImageNet accuracy, outperforming its supervised counter-\n     \
  \                                             part by 2.0%"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 372b2a64cbb263f29f37b80faae23bce4ae66cf792793c490f268bc8158e8e16
---

# ARM: Autoregressive Pretraining with Mamba in Vision (Technical Report)

ARM is an autoregressive pretraining method for vision Mamba models. It groups adjacent 16×16 patches into larger prediction clusters (ablations show 64×64 clusters, i.e., 9 prediction units, work best), maps 2D images to 1D sequences in row-major order, and introduces MambaMLP: a unidirectional single-scan Mamba layer during pretraining that switches to 4 scans for bidirectional modeling at fine-tuning, with SwiGLU MLPs. After ImageNet-1K pretraining (1600 epochs for ARM-B/L, 800 for ARM-H, 192×192 input), ARM-B reaches 83.2% ImageNet Top-1 (2.0% above its supervised counterpart), ARM-L 84.5%, ARM-H 85.0% (85.5% with 384×384 fine-tuning), while supervised Vim-H collapses at huge scale. ARM-B pretraining takes ~34 hours on 8×A5000, about half of MAE; out-of-distribution gains over supervised Vim on ImageNet-A/R/Sketch range from 1.8% to 7.4%. Ablations show randomizing prediction order hurts (82.5%→81.5%), and normalized pixels with MSE loss beat dVAE tokens and unnormalized pixels.

## Practical use

Useful for learning how to do autoregressive visual pretraining on Mamba/SSM architectures, with concrete ablation findings on prediction-unit granularity, scan order, and decoder design, plus the MambaMLP vs. Vim-block differences between pretraining and fine-tuning; code at github.com/OliverRensu/ARM.

## Evidence and limitations

Results mostly cover ImageNet-1K classification and its out-of-distribution variants, not detection or segmentation; efficiency numbers depend on specific hardware (8×A5000). The report is a preprint (under review) without peer review, and ARM-B at 224×224 still trails hybrid VMamba-B (83.2% vs 83.9%).

[Source](https://arxiv.org/pdf/2406.07537)
