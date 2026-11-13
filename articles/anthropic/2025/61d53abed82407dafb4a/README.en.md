# Inverse Scaling in Test-Time Compute

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-22

The researchers constructed tasks where longer reasoning reduces accuracy, spanning counting with distractors, regression with spurious correlations, complex constrained deduction, and AI risk assessment. They identify distinct failure modes: models may be distracted by irrelevant information, overfit to question phrasing, or lose track of constraints in long reasoning chains; in one evaluation, the share of Claude Sonnet 4 answers expressing willingness to be shut down fell from 60% to 47%. The authors recommend testing capability and safety across reasoning budgets rather than assuming more compute always improves performance.

## Practical use

Provides counterexamples for budget selection and evaluation design of reasoning models, useful for checking over-reasoning on simple tasks, robustness to distractors, and behavioral changes over long reasoning.

## Evidence and limitations

The tasks were purpose-built to expose inverse scaling and do not represent overall trends across all tasks; the self-preservation results measure expressed answers and cannot directly imply genuine willingness or corresponding actions, and most models remained stable on safety tasks.

[Source](https://alignment.anthropic.com/2025/inverse-scaling)
