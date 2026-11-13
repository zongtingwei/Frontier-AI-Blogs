---
article_id: 90184b0d09ceaa8b2866
source_content_hash: 35ad836fc46f665808e7af2a720b3d70636e01b4d683c9d5b343f5fb06b60549
source_summary_hash: 72d2b67cc36769f7d82f68be332ba574c4e5d10b17cf0aec2b4f5883d9d04d23
generated_at: '2026-11-13T10:56:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve created a three-step method to assess how well a model performs
  against a new held-out type of distortion.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: c80d82ca872dfbbba2d7b5a598bf87fae175144386e69ac500e62b77e55c7347
---

# Testing robustness against unforeseen adversaries

The article proposes a method for evaluating model robustness against unforeseen attacks, together with the UAR metric, which compares a model's robustness to a given attack with an adversarially trained defense that had prior knowledge of that attack. The method emphasizes holding out perturbation types different from those used in training and testing across calibrated ranges of perturbation strengths. Experiments show that defense capabilities gained against known perturbations may not transfer and can even weaken performance under other attacks, so the authors recommend broadening attack types rather than only testing common norm-based perturbations.

## Practical use

Provides a concrete framework for evaluating adversarial defenses: hold out attack types, calibrate strength ranges, and set an informed-defense reference, reducing false security from single tests.

## Evidence and limitations

UAR is a relative metric measured against a reference defense, so a score near 100 does not mean absolute safety; conclusions depend on the tested attacks and strength ranges and cannot cover all real-world attacks.

[Source](https://openai.com/index/testing-robustness)
