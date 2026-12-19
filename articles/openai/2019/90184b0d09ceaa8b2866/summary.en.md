---
article_id: 90184b0d09ceaa8b2866
source_content_hash: 1316ec303e1635887f29c86eebc4729528aef462c3a7d34096202e2e19524b66
source_summary_hash: 12578dfa759503b65aefab37d4e585b966e893df12c5452d8ca1e193316d0a7e
generated_at: '2026-12-19T06:35:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: robustness against one type of distortion
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:18+00:00'
  input_hash: c4be820108f70960abd81d27aea18a4d67c798e2932a03924a92b685d8aa5672
---

# Testing robustness against unforeseen adversaries

This blog covers OpenAI's three-step evaluation method: test models on multiple distortion types dissimilar to training (e.g., L1, L2-JPEG, Elastic, Fog), use a wide range of distortion sizes calibrated with a strong model, and compute a UAR score using adversarially trained models as a baseline. Results show that robustness to a known distortion generally does not transfer to unseen distortions and may even reduce it.

## Practical use

Useful for designing adversarial robustness evaluations: avoid testing only L∞ or L2 distortions, and use the code package's attack implementations, pretrained models, and calibrated distortion sizes to compare models against strong defenses that know the attack type via UAR scores.

## Evidence and limitations

Conclusions are based on experiments with image classifiers and the listed distortion types; a UAR near 100 only indicates parity with adversarial training defenses aware of that attack, which is a demanding target, and the blog presents no models achieving this level.

[Source](https://openai.com/index/testing-robustness)
