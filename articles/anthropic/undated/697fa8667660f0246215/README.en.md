# Kai delivers preemptive exposure management with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Kai uses Claude, accessed via Amazon Bedrock, as a security analysis layer: deterministic algorithms first clean, deduplicate, and validate data, then agents correlate scan results, assets, and threat intelligence to generate remediation plans. One company reports triaging 250 million vulnerabilities investigated in 20 hours; another case processed 2.5 million software composition analysis findings in under an hour, classifying 99.5% as false positives.

## Practical use

Concrete guidance for security agent design, including pre-model data processing, choosing Sonnet or Opus per task, and chaining analysis, ticketing, remediation, and verification into a pipeline.

## Evidence and limitations

Scale, false-positive rates, and hours saved come from company reports, with no independently labeled data, false-negative rates, or full evaluation methods disclosed. Generating remediation plans is not the same outcome as blocking real attacks.

[Source](https://claude.com/customers/kai)
