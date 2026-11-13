---
article_id: 7444293e8aabe8f71ce7
source_content_hash: a0edd88da3ad19a078c3c2b476a08d4609e98f5d391602e7957133f497472b6d
source_summary_hash: f9352fb99ac8f4d8d504a2ae427369739530b87f309cc3274ac9705d31658649
generated_at: '2026-11-13T10:53:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The present work evaluates 32 attacks of 5 different types against
  models adversarially trained
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: 2b501de5d72130b2cb8ae5923081407a51494a94bf071bbbcc5939b5d64de52e
---

# Transfer of Adversarial Robustness Between Perturbation Types

The study examines whether deep networks' robustness to one perturbation type transfers to others, applying 32 attacks across 5 types to adversarially trained models on a 100-class ImageNet subset. Results show that assessing transfer requires covering different perturbation magnitudes, and defense against one perturbation does not necessarily improve robustness to other types and sometimes degrades it, leading the authors to recommend multi-type, multi-magnitude defensive evaluation.

## Practical use

It directly informs the design of adversarial defense testing matrices, reminding evaluators not to use a single attack type as a proxy for overall robustness.

## Evidence and limitations

These are empirical results on a specific data subset, set of trained models, and attack collection; the summary omits the concrete attack list, effect numbers, and any guarantees for arbitrary perturbations.

[Source](https://openai.com/index/transfer-of-adversarial-robustness-between-perturbation-types)
