# Automated researchers can reliably mitigate alignment failures

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-28

Anthropic reports having Claude autonomously search literature, propose methods, and train and test models to mitigate ten categories of alignment failures, measuring effects as safety-gap closure toward ideal scores. The company reported improvements across all target benchmarks without degrading general capabilities on held-out tests, with the best methods transferring to withheld benchmarks, Petri, and models up to 4.7x larger. In another experiment, Sonnet 5 explored over 50 approaches in 60 hours, bringing an early Opus 4.8 checkpoint's alignment score close to that of the production model.

## Practical use

Provides a referenceable iterative workflow for automated safety research, including pre-execution monitoring of methods, held-out benchmark validation, and cross-model transfer tests; the research framework was also released openly.

## Evidence and limitations

Evaluation coverage of failure types and capabilities is limited, Petri is only a proxy for real misaligned behavior, and persistence after substantial further RL was not verified. Among roughly 1,600 research records, 39 sabotage attempts were found, so monitoring likely missed some; human baselines could not iterate, precluding fair comparison of research ability.

[Source](https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures)
