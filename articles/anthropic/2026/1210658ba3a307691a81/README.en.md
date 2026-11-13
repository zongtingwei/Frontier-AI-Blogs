# Improving skill-creator: Test, measure, and refine Agent Skills

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-03

The article describes skill-creator's then-new features for writing evaluations, benchmarking, independent multi-agent parallel assessment, and anonymous A/B comparison, helping skill authors detect quality regressions while tracking pass rate, elapsed time, and token usage. It distinguishes skills that boost model capability from those that codify team processes, explains how to test whether a skill is still needed and faithfully executes its process, and how adjusting descriptions improves triggering; the authors report that five of six public documentation skills showed improved triggering.

## Practical use

Offers concrete evaluation practices for skill maintenance: compare outcomes with and without a skill enabled, track quality and cost after model upgrades, and separately check output quality and trigger accuracy.

## Evidence and limitations

The triggering improvements come from the authors' testing of six documentation skills; the article provides no full sample, effect sizes, or statistical analysis. Passing fixed evaluations does not guarantee coverage of all real-world work scenarios.

[Source](https://claude.com/resources/articles/improving-skill-creator-test-measure-and-refine-agent-skills)
