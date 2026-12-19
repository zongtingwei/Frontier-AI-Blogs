---
article_id: 0ea53cd481f01fe279b8
source_content_hash: 07f29fa2c2232aeec29805797d25e4827de238d47f3a677ee1f7e720727b0993
source_summary_hash: a7081fbc7539c3597dd2c16da49c2c558c5fd99cefccc76702d4849121ad0247
generated_at: '2026-12-19T06:35:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By adding random rotations, translations, scales, noise, and mean shifts
  to our training perturbations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: cec731e5d169c48239953a7aac89144c31140b631b713de57c465c2d233c2574
---

# Robust Adversarial Inputs

OpenAI used projected gradient descent against an ensemble of classifiers over randomly scaled inputs to generate scale-invariant adversarial examples. Even modifying only pixels in the cat region caused Inception v3 to misclassify a cat image as a desktop computer across multiple scales. Adding random rotations, translations, scales, noise, and mean shifts to the perturbations produced a single adversarial example robust to an entire distribution of transformations. Experiments also showed that a mere 1.002x scaling made the adversarial label fail, indicating that ordinary adversarial examples are fragile under image transformations.

## Practical use

Demonstrates a concrete optimization technique for generating adversarial examples robust to transformations like scaling, useful for evaluating image classifiers under multi-view and multi-scale inputs, and rebutting the claim that self-driving cars are hard to maliciously fool because they capture images from many angles.

## Evidence and limitations

Experiments were digital-image-level studies using Inception v3 trained on ImageNet; the blog does not address actual safety validation of self-driving systems.

[Source](https://openai.com/index/robust-adversarial-inputs)
