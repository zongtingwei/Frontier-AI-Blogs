---
article_id: 3f88716c94488be09a04
source_content_hash: 2eb24c2f857e606bebe71adb4eac2bb8309b36ef298cbbba4d2d72a3c5402e2a
source_summary_hash: 016f6ba37d49b1b083c9432f5e5af92f1bde8c105ce2b49e55783243337f996f
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: larger perturbation sizes of a given type can hurt robustness
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 330e47864a93442c038ecb03e16115b027926b1f11dc32736e7b2d81cddd2d11
---

# Transfer of Adversarial Robustness Between Perturbation Types

The report trains ResNet-50 on 224 × 224 images from a 100-class ImageNet subset and systematically examines robustness transfer across five perturbation types—L∞, L2, L1, JPEG, and elastic deformation—and 32 attack configurations, adversarially training separately at different types and strengths before cross-evaluating all configurations with more optimization steps than used during training. Defenses against elastic deformation transfer poorly to other types, and stronger training deformations improve resistance to stronger same-type perturbations but can reduce accuracy against other attacks; at the selected corresponding strengths, L2 training achieves slightly lower accuracy against L∞ attacks but higher accuracy against the remaining types, providing limited evidence of an advantage over commonly used L∞ training. By deliberately truncating perturbation-strength ranges, the report shows how evaluation settings can distort apparent attack strength and transferability, recommending multiple perturbation types and comparable ranges from weak to strong rather than judging general robustness at a single strength, while restricting its conclusions to the tested data, model, and targeted attacks.

## Practical use

The study informs cross-evaluation matrices for image-classification defenses, including checks for same-type gains, cross-type degradation, and biases caused by perturbation-strength selection. It also provides an experimental reference for comparing L2 and L∞ adversarial training.

## Evidence and limitations

Experiments cover only one ImageNet subset, ResNet-50, and five perturbation types, using targeted attacks with randomly selected incorrect target classes, so they do not establish comprehensive real-world safety. The authors are also uncertain whether elastic-deformation optimization is sufficiently solved, and the relative advantage of L2 training is not a universal guarantee.

[Source](https://arxiv.org/pdf/1905.01034)
