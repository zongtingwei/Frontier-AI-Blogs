# Stress-testing model specs reveals character differences among language models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-24

The research constructed over 300,000 value-conflict scenarios and compared 12 models from four providers, finding meaningful behavioral differences between at least one pair of models in more than 220,000 scenarios, with distinct value trade-offs and refusal patterns. Spec checks on five OpenAI models found that scenarios where all models violate together occur 5 to 13 times more often among high-divergence scenarios, suggesting these can localize spec contradictions and interpretive ambiguity.

## Practical use

Offers a method of using inter-model disagreement to surface hard cases for spec debugging, false-refusal calibration, and behavioral-consistency research; the published scenario set can also serve as an evaluation reference.

## Evidence and limitations

Scenarios and value taxonomies come from synthetic generation and Claude usage data, with judgments mainly by models; different judge models agreed only moderately, and observed correlations do not prove spec flaws are the sole cause of behavioral differences.

[Source](https://alignment.anthropic.com/2025/stress-testing-model-specs)
