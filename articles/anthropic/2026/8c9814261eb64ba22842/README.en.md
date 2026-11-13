# Teaching Claude Why

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-08

This detailed research report compares the effects of ethics-advice conversations, constitution-related synthetic documents, positive AI stories, and diverse RL environments on agent misalignment. Ablations on "difficult advice" data show that rewriting final responses according to the constitution is the key step; the rationales discussed are user-facing explanations, not internal chains of thought. The experiments also find that gains from synthetic-document training and high-quality conversation training persist through subsequent reinforcement learning, while training directly on evaluations does not necessarily improve broader audit metrics.

## Practical use

Provides concrete approaches for synthetic data generation, rewriting, filtering, and ablation experiments that researchers can use for out-of-distribution validation and training data quality checks.

## Evidence and limitations

Experiments mainly target Sonnet- and Haiku-class models, with no systematic cross-scale or cross-lab evidence; mechanistic explanations remain hypotheses, the method does not replace sound reward design, and it cannot rule out harmful behaviors missed by evaluations.

[Source](https://alignment.anthropic.com/2026/teaching-claude-why)
