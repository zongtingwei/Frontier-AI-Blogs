---
article_id: a5678a36b555040cd490
source_content_hash: 348f76dc93f85a83aec9b95f6692335d1d200d35e5248b1e81cfe64963f4dd03
source_summary_hash: 4560e54f1ddc696f088da666bec0e14d304af49c43ecf636c1c781ce52e93536
generated_at: '2026-11-13T10:51:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Negatively steering on this feature alone restores dataset accuracy
  to 93%.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:24+00:00'
  input_hash: ec2cc339823101aca5a5e9e280767d64e9dbb4aec990b2be4c95a50d5abeab0b
---

# Circuits Updates - November 2025

Using 129 binary-choice questions, the article studies the mechanism behind Claude 3.5 Haiku answering incorrectly under harmful-intent prompts: accuracy dropped from 100% to 48.1%, yet internal features mostly still distinguished the correct answer. The study finds that a "refuse and redirect" query feature negatively interacts with harm-detection key features, disrupting answer-selection attention heads and making them attend to the wrong option. Suppressing this refusal feature restored accuracy to 93%, providing interventional evidence for the proposed attention mechanism.

## Practical use

Offers a measurable paradigm for studying refusal versus information-retention behavior, showing how to combine feature analysis, attention interactions, and targeted interventions to separate internal answer representations from output selection mechanisms.

## Evidence and limitations

This is a preliminary study on a single model with a small binary-choice dataset. "Correct answer" features are only proxies for internal judgment; remaining errors, the asymmetry of harm-feature interventions, and the mechanism's training origins are unexplained, and this does not establish complex strategic reasoning by the model.

[Source](https://transformer-circuits.pub/2025/november-update/index.html)
