# Upgrading the Moderation API with our new multimodal moderation model

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-26

OpenAI's GPT-4o-based omni-moderation-latest extends content moderation to text and images, adds two text-only categories for unlawful behavior, and provides calibrated probability scores. Officially reported internal evaluations across 40 languages showed a 42% multilingual improvement over the previous model, with 98% of tested languages improved; at the time, image moderation covered six categories related to violence, self-harm, and sexual content. The API is free for developers but subject to rate limits by usage tier.

## Practical use

Helps developers design image-and-text moderation workflows, set thresholds by risk category, and assess upgrade needs for non-English content moderation.

## Evidence and limitations

The improvement figures come from official internal evaluations without sufficient detail on metrics or sample composition; image support does not cover all categories, notably sexual/minors, so it cannot be treated as complete multimodal safety coverage.

[Source](https://openai.com/index/upgrading-the-moderation-api-with-our-new-multimodal-moderation-model)
