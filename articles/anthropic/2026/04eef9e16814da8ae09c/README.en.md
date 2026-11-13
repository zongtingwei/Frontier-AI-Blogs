# Donating our open-source alignment tool

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

Petri 3.0 updates the open-source alignment testing tool and transfers its development to the non-profit AI evaluation organization Meridian Labs, aimed at increasing the tool's independence and the credibility of its results. Petri uses an auditor model to simulate scenarios and a judge model to score the target model's misaligned behavior; the new version splits auditor and target components, uses Dish with real system prompts and runtime harnesses to improve test realism, and integrates Bloom for in-depth evaluation of specific behaviors. Per Anthropic, Petri has been used for alignment evaluations of every Claude generation since Claude Sonnet 4.5.

## Practical use

Offers a reference for teams building model-behavior audit pipelines, especially combining broad scenario screening with targeted testing for behaviors like deception and sycophancy.

## Evidence and limitations

The article provides no accuracy or false-positive comparisons for the new version. Improved scenario realism does not guarantee models won't recognize tests, and automated model scoring is not equivalent to safety assurance in real deployments.

[Source](https://www.anthropic.com/research/donating-open-source-petri)
