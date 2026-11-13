# Sora System Card

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-09

The system card describes Sora at the time accepting text, image, and video inputs to generate videos up to 1080p and 20 seconds, built on diffusion models, Transformers, and spacetime patch representations. It details training data filtering, input/output moderation, likeness restrictions, and safety and provenance measures including C2PA metadata, watermarks, and internal reverse search. The company reports over 15,000 generations in external red teaming, which informed protections against content involving minors, pornography, deepfakes, and election misinformation.

## Practical use

A reference for risk reviews of video generation products, helping check whether uploaded material, editing tool combinations, output moderation, and content provenance form layered defenses, and how red team findings translate into concrete measures.

## Evidence and limitations

Evaluations covered specific samples and attack scenarios, and election filter tests used synthetic prompts, so they are not overall safety rates in real environments. Some accuracy figures in the age-classification table are inconsistent with listed counts; the document acknowledges false positives, potential bias, and reliance on propagation context, and provenance measures do not guarantee misinformation is eliminated.

[Source](https://openai.com/index/sora-system-card)
