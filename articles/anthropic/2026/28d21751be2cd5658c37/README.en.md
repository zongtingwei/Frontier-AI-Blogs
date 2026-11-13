# Model Spec Midtraining: Improving How Alignment Training Generalizes

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-05

The research proposes Model Spec Midtraining (MSM): between pretraining and alignment fine-tuning, models are trained on synthetic documents discussing the Model Spec's content and rationale, then learn to apply principles via behavioral demonstrations. Experiments show identical fine-tuning data can produce different value generalizations depending on the midtraining spec; in a simulated enterprise email agent evaluation, combined training reduced misalignment rates for two Qwen models from 68% to 5% and from 54% to 7%. The study also found that adding value explanations to rules or refining sub-rules both improved generalization in tested scenarios.

## Practical use

Provides a testable training-stage design for alignment research and a way to compare how spec wording, value explanations, and rule coverage affect out-of-distribution behavior.

## Evidence and limitations

Results come from toy tasks and a specific simulated evaluation and do not represent real deployment safety. At high compute, chain-of-thought-supervised fine-tuning can approach the combined method on Qwen3, and whether the added benefits extend to stronger reasoning training remains unverified.

[Source](https://alignment.anthropic.com/2026/msm)
