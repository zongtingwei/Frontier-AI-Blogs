# cubic ships code 60x faster with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The code review platform cubic uses Claude Sonnet 4 with codebase navigation tools to inspect changes, ordering files by dependency relationships, generating architecture diagrams, and producing high-confidence improvement suggestions. The company reports first-review time dropped from two hours to two minutes, a 60x faster feedback cycle; after two weeks of use, code delivery speed rose 28% and 98% of AI comments received positive developer feedback. The goal is to relieve the review bottleneck that emerges as AI accelerates code generation.

## Practical use

Offers concrete ideas for building code review products: dependency-ordered file presentation, visualization of architectural changes, and confidence thresholds for suggestions tuned to team preferences.

## Evidence and limitations

Metrics are company-reported with no disclosed sample size, controls, or defect rates; the 60x figure refers to first-feedback speed, not overall delivery speed. Confidence calibration and positive feedback do not substitute for correctness verification.

[Source](https://claude.com/customers/cubic)
