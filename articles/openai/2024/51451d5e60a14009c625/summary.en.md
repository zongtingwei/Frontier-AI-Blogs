---
article_id: 51451d5e60a14009c625
source_content_hash: 67c89827226a54e7ef3df62088f750471ab8ed1fba02dfc24a31366b7e4a9928
source_summary_hash: 47c129423fb73cb09e70fee1ededa4a68f7259d95a0be62e11857cbd4bd81108
generated_at: '2026-11-13T10:50:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the new model can evaluate the likelihood that an image, in isolation
  or in conjunction with text
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:03+00:00'
  input_hash: 2985ae21f9aacd0f2f6bda44ec3f7308435bc84e763a4b388035a128cbaf1875
---

# Upgrading the Moderation API with our new multimodal moderation model

OpenAI's GPT-4o-based omni-moderation-latest extends content moderation to text and images, adds two text-only categories for unlawful behavior, and provides calibrated probability scores. Officially reported internal evaluations across 40 languages showed a 42% multilingual improvement over the previous model, with 98% of tested languages improved; at the time, image moderation covered six categories related to violence, self-harm, and sexual content. The API is free for developers but subject to rate limits by usage tier.

## Practical use

Helps developers design image-and-text moderation workflows, set thresholds by risk category, and assess upgrade needs for non-English content moderation.

## Evidence and limitations

The improvement figures come from official internal evaluations without sufficient detail on metrics or sample composition; image support does not cover all categories, notably sexual/minors, so it cannot be treated as complete multimodal safety coverage.

[Source](https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model)
