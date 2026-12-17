# Sora System Card

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-09

OpenAI's Sora is a video generation model accepting text, image, and video inputs, producing up to 1080p and 20 seconds, built on a diffusion-plus-transformer architecture and reusing DALL·E 3's recaptioning technique for better prompt adherence. The system card describes layered safety measures: pre-training data filtering, multimodal moderation classifiers, custom LLM filtering, output classifiers, and blocklists; external red teaming from September to December 2024 across nine countries involved over 15,000 generations and found that medical-context or sci-fi prompts could weaken safeguards against sexual content. It reports a minor-detection classifier on a ~5,000-image evaluation set with 80.95% precision and 97.86% recall; nudity and suggestive-content moderation reached 97.25% input accuracy and 97.59% end-to-end; a deceptive-election-content filter achieved 98.23% recall and 88.80% precision. Source data includes public data, partner proprietary data (e.g., Shutterstock, Pond5), and human feedback data.

## Practical use

Useful for understanding how layered safety measures—data filtering, input/output classifiers, red teaming, and product policies—are combined before launching a video generation product, along with concrete provenance practices like age limits, phased rollout of likeness uploads, C2PA metadata, and visible watermarks. The reported classifier metrics are a reference for designing video content moderation systems.

## Evidence and limitations

All metrics are OpenAI self-reported, based on internal evaluation sets of roughly 200 or 500 samples, and may not reflect real-world performance. OpenAI acknowledges classifiers may misclassify adults or non-photorealistic depictions of children, and the age-prediction model may have racial bias; deceptive election content was evaluated on synthetic prompts, and minors' likeness uploads were disallowed during the pilot with likeness uploads limited to some users.

[Source](https://openai.com/index/sora-system-card)
