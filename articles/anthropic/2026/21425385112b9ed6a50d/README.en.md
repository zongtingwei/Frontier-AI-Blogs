# A “diff” tool for AI: Finding behavioral differences in new models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-13

The article presents Dedicated Feature Crosscoder, a cross-model interpretability method using shared and model-specific feature dictionaries to screen for latent behavioral differences between models. In the open-weight models compared, the research identified features tied to political stance and copyright refusals, and verified that amplifying or suppressing features changed some output behaviors. The authors position it as a high-recall screening tool for narrowing many candidate features down to directions worth auditing further.

## Practical use

Offers an audit path beyond benchmarks for model upgrades: first locate internal representation differences, then test their link to specific behavior via intervention experiments.

## Evidence and limitations

The method has not yet been applied to frontier models, and model-specific features are only meaningful relative to the compared models; it cannot determine whether behavior came from deliberate training or data influence. Many candidate features do not correspond to substantive risks, and some suppression experiments showed no clear effect.

[Source](https://www.anthropic.com/research/diff-tool)
