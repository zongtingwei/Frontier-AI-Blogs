# How Fyxer Built an AI Executive Assistant People Trust

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-14

Fyxer combines OpenAI models with over 500,000 hours of labeled executive assistant workflows, splitting email handling into 30–50 specialized models for reply classification, intent analysis, memory retrieval, and draft generation. The system forms a self-training loop through supervised fine-tuning, LoRA, and Direct Preference Optimization (DPO) based on user edits, with each change rolled out only after reaching statistical significance in A/B tests. The blog reports 53% of AI drafts are accepted unchanged, ARR grew from $1 million to $32 million in 2025, and 90-day retention exceeds 90%.

## Practical use

Offers builders of high-context AI products three concrete methods: splitting a single text generation task into multiple narrow specialized models, fine-tuning on real job workflow data, and converting user edit behavior into DPO training data validated with A/B testing.

## Evidence and limitations

The reported figures (53% draft acceptance, retention, ARR) are Fyxer's own self-reported numbers, not third-party evaluations; the approach is limited to an email assistant product and its applicability to other domains is unverified; the future plans section is company vision rather than results.

[Source](https://openai.com/index/fyxer)
