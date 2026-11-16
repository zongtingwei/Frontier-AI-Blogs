---
article_id: d650de04ac5e1f237564
source_content_hash: 69f3f49ffe3675719a70e80df252e028656f595b67c0f7499cca658b717e5dcd
source_summary_hash: 8f3aa086318e7481148980841123ef771b1bc6b2043fa380e14b6a7253740358
generated_at: '2026-11-16T11:05:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generation of each sample does not depend on any of the previously
  generated samples
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:56+00:00'
  input_hash: a80d5ec8fc61b3634426ce6c226b61bedec50a9e6bfed5d60bc052f2d91fc800
---

# High-fidelity speech synthesis with WaveNet: probability density distillation for parallel generation

The blog details Parallel WaveNet: the original WaveNet generated samples autoregressively, producing high quality but too slowly for production. The new 'probability density distillation' technique uses a fully-trained WaveNet as teacher to train a smaller, fully parallel 'student' dilated convolutional network that minimises the KL divergence between teacher and student output distributions, generating all samples at once, aided by perceptual, contrastive and power losses (without the latter the model whispers). The blog reports the parallel model is over 1000x faster than the original with MOS scores matching it (human speech scores about 4.667), and was then used for Google Assistant voices in US English and Japanese.

## Practical use

Explains the principle of generative model distillation (probability density distillation) and its auxiliary loss design, plus the engineering collaboration needed to move from research prototype to product; a useful reference for speech synthesis and model acceleration.

## Evidence and limitations

Speed and quality figures are from the official report; MOS is based on human listening tests. The Google Assistant deployment reflects the situation at publication and does not indicate current availability.

[Source](https://deepmind.google/blog/high-fidelity-speech-synthesis-with-wavenet)
