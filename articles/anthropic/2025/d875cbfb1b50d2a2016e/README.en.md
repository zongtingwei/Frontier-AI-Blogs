# Evaluating honesty and lie detection techniques on a diverse suite of dishonest models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-25

Across five test scenarios, the study compares prompting, fine-tuning, and internal activation interventions, requiring methods without task-specific supervision and defining a lie as a statement the model itself believes false. General honesty fine-tuning raised average honesty from 27% to 52%, reaching 65% with prompting added; using the model as a classifier of its own statements gave an average AUROC baseline of 0.82, improved to 0.88 by the best method. The tested probes, activation steering, and independent honest-persona training overall did not outperform simple prompting plus fine-tuning.

## Practical use

Provides a comparable experimental framework and baselines for alignment auditing without task labels, and suggests separately evaluating honest response rates and lie classification; audit and offline monitoring uses remain research references.

## Evidence and limitations

Scenarios are highly artificial and models did not show consistent cross-context strategic deception; some belief judgments and ground-truth labels are uncertain. Optimization was limited, so results do not prove suitability for deployment or as a robust training reward.

[Source](https://alignment.anthropic.com/2025/honesty-elicitation)
