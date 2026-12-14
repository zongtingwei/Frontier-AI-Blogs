# Protecting the wellbeing of our users

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-18

An Anthropic blog post describes Safeguards team measures for user mental health. Claude is trained via system prompts and reinforcement learning to respond empathetically to suicidal and self-harm topics and direct users to professional help; classifiers deployed on Claude.ai detect relevant conversations and display a banner with crisis resources from ThroughLine covering over 170 countries. Anthropic reports Opus 4.5 appropriately responds to 98.6% of high-risk single-turn requests, 86% in multi-turn scenarios, and 91% in stress tests continuing old conversations; sycophancy evaluations show the new model significantly outperforms Opus 4.1, with the Petri auditing tool open-sourced. The post also notes Claude.ai requires users to be at least 18 years old.

## Practical use

Shows how an AI product trains for sensitive mental-health conversations, deploys product interventions (classifiers and resource banners), and designs evaluations including single-turn, multi-turn, and prefill stress tests with concrete results. Petri is an open-source sycophancy auditing tool usable for cross-model comparison.

## Evidence and limitations

The figures are Anthropic's self-reported evaluation results, using synthetic prompts or anonymized real conversations, and some evaluations ran without system prompts. Prefill tests measure correction from old-model conversations rather than performance on new conversations, and company-described measures should not be equated with third-party verification.

[Source](https://www.anthropic.com/news/protecting-well-being-of-users)
