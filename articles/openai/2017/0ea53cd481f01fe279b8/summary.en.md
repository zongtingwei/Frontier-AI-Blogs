---
article_id: 0ea53cd481f01fe279b8
source_content_hash: 27c651664fef76f19cdcc4c1df93202c14a680548cae45ab7f0d31d02c3bf328
source_summary_hash: 8c391500abc2c44e82992285b1777271d46181d9ea5420b243bbc155f54ae695
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we can create a single perturbed image that is simultaneously adversarial
  at all desired scales.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: bac110eea5232d88aeda51923445906fc7156494cbe7356332db617a8fa9195c
---

# Robust Adversarial Inputs

The article demonstrates adversarial images that fool classifiers across multiple scales and viewpoints, exemplified by a cat image misclassified as a computer by Inception v3 when ordinary perturbations can fail under slight rescaling. The researchers extended the optimization objective to an ensemble of classifiers over randomly transformed inputs, so one perturbation remains adversarial at multiple scales. After adding rotations, translations, noise, and mean shifts, the authors report the example remained adversarial under randomly drawn instances of these transformations at test time.

## Practical use

A reference for vision model security evaluation: test perturbations specifically optimized to persist across input transformations, rather than only single-viewpoint attacks.

## Evidence and limitations

The article mainly shows image classification examples tested within the chosen transformation distribution. It does not validate attacks on real autonomous driving systems or in all physical environments.

[Source](https://openai.com/index/robust-adversarial-inputs)
