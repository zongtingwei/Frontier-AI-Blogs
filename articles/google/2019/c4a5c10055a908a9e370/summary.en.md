---
article_id: c4a5c10055a908a9e370
source_content_hash: b10762ab881acc8882a199f5dec697d6f7e25215f0847a2c0f378e1c01cba24c
source_summary_hash: 055c3e5a398adf872338db1d8c6e56324d192f98d19ce6cd89f0d6045970ac11
generated_at: '2026-11-16T15:50:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: large Generative Adversarial Networks trained on the complex Kinetics-600
  dataset are able to produce video samples
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: c93afa83485ed147a8727f3eb0cfb113fcd3e8457f4c6d5996d4782947373dd1
---

# Adversarial Video Generation on Complex Datasets

This report introduces Dual Video Discriminator GAN (DVD-GAN), built on the BigGAN architecture with a scalable video generator and two discriminators: a spatial discriminator that scores k=8 randomly sampled full-resolution frames individually, and a temporal discriminator that scores the whole video after 2×2 average-pool downsampling, cutting the pixels the discriminators must process by 58% for 128×128, 48-frame video. Trained on Kinetics-600 (about 500,000 videos, 600 classes) using 32–512 TPU replicas with Adam for 12–96 hours, the model generates up to 256×256 resolution and 48 frames (about 4 seconds). Key results: class-conditional Kinetics-600 video synthesis (e.g., 12 frames/64×64 without truncation FID 0.85, IS 53.81; 48 frames/64×64 IS 104.09), UCF-101 synthesis IS 32.97 surpassing the prior best TGANv2 (24.34), and frame-conditioned prediction model DVD-GAN-FP achieving FVD 69.15 on Kinetics-600 versus Video Transformer's 170±5, though slightly worse on BAIR robot pushing (FVD 109.8 vs. 94±2). The report notes part of the UCF-101 IS gain comes from memorizing training data, recommends the more complex Kinetics-600 as a benchmark for generative video modeling, and ablations show 4×4 downsampling and random cropping in DT significantly reduce IS while increasing k beyond 8 in DS yields diminishing returns.

## Practical use

Explains the scalable spatial/temporal discriminator decomposition for video GANs and its concrete compute savings; provides the first quantitative Kinetics-600 synthesis baselines and ablation findings for comparing later video generation work; the analysis of UCF-101 memorization and metric failure informs benchmark dataset selection.

## Evidence and limitations

Results come from 2019-era models trained on TPU pods; reported FID/IS/FVD depend on specific I3D or C3D feature extractors, and metrics for videos of different lengths are not directly comparable. The Kinetics-600 results have no prior work to compare against (self-established baselines); the UCF-101 IS gain partly reflects training-data memorization and is not evidence of generalization; the FVD comparison used settings differing from the original FVD implementation (avgpool features, I3D trained on Kinetics-600).

[Source](https://arxiv.org/pdf/1907.06571)
