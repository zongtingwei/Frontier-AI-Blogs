# Fine-Tuned Lie Detectors Failed to Generalize

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-21

Researchers elicited lies from open-weight models across twelve controlled scenarios, collecting roughly 200,000 labeled samples, and trained detectors on half the lie categories while holding out the other half for testing. After LoRA fine-tuning, Gemma-series models' in-distribution AUROC improved from 0.60 to 0.95, but cross-category performance was only about 0.70–0.75, and direct prompting of larger models was often better. Transfer performance tracked surface-feature similarity rather than a general deception-detection capability.

## Practical use

Provides safety-classifier research with a negative result, public data, and a cross-category evaluation approach, suggesting out-of-distribution performance should be reported alongside strong prompting baselines.

## Evidence and limitations

About a quarter of labels changed after model-judge review, and the boundary between deception and confusion remains unreliable. Results are limited to the tested models, LoRA, and controlled scenarios, and do not directly verify strategic deception or internal mechanisms in real deployments.

[Source](https://alignment.anthropic.com/2026/lie-detectors)
