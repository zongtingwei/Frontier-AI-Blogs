# Automating eval design and hillclimbing with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-28

The article introduces the build-eval and hillclimb commands in the claude-api skill: first build evaluations that mirror production tasks and are human-calibrated, then iteratively modify prompts, skills or model configurations, using a held-out set to check for overfitting. The workflow emphasizes grader consistency, environment isolation, confidence intervals and noise control, reverting changes that regress. In an internal customer-support benchmark of 44 tickets, the final configuration raised accuracy on 14 held-out tickets from 78.6% to 90.5% at about one-fifth the cost.

## Practical use

Offers a concrete workflow from sample collection and grader calibration to revertible optimization, suited to building agent evaluations that track both quality and cost.

## Evidence and limitations

The example is an internal small-scale benchmark that does not directly represent production gains; multi-round configuration selection against a held-out set still risks selection bias, and score changes after modifying tasks or graders are not all capability improvements.

[Source](https://claude.dev/blog/automating-eval-design-and-hillclimbing)
