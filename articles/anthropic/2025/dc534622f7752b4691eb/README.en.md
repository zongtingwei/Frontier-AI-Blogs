# Enhancing Model Safety through Pretraining Data Filtering

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-19

Researchers used classifiers to identify and remove harmful CBRN information from pretraining corpora, then trained models from scratch on equal sample counts for paired comparisons. At a mid-scale model size, accuracy on harmful capability evaluations at a designated threshold fell from 33.7% to 30.8%—a relative drop of roughly 33% after subtracting a 25% random baseline—with no significant decline measured in nearby beneficial capabilities. In actual filtering, a small fine-tuned classifier outperformed a setup adding a prompt-based classifier review layer, showing that classification scores on synthetic data may not predict filtering performance on real corpora.

## Practical use

Offers a transferable experimental design for training data governance: controlling training sample size, evaluating adjacent benign scientific capabilities, and correcting harmful-capability changes against a random baseline.

## Evidence and limitations

The 33% is not a raw accuracy drop, let alone a real-world harm reduction; the evidence comes from model evaluations, and separating dual-use knowledge remains difficult. How much capability malicious fine-tuning or in-context prompting could recover is still an open question.

[Source](https://alignment.anthropic.com/2025/pretraining-data-filtering)
