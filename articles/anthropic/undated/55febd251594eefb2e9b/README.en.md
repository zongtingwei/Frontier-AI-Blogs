# Caylent turns months of migration work into days with Claude Agent SDK

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Caylent rebuilt its Accelerate tool using the Claude Agent SDK, running agents via Amazon Bedrock inside customer AWS accounts that specialize in inventorying objects, dialect conversion, validation, and summarization, with engineers verifying edge cases and final outputs. Per the company report, the Arborgold project identified 1,850 obsolete objects out of 2,500 stored procedures, and migration effort fell from an estimated 2,600 hours to about 220 hours. Other projects also reported faster migrations and license cost savings, and the application has expanded to pre-sales assessments and cloud operations remediation.

## Practical use

Provides a concrete process reference for database modernization: first identify unused objects, then convert and validate, combining deterministic scripts, minimal tool permissions, audit logging, and human acceptance.

## Evidence and limitations

Efficiency and savings figures are self-reported customer cases without independent controls; the reduced hours are also affected by clearing out obsolete code and cannot be fully attributed to model translation ability, and the 77% database cost reduction is a projection.

[Source](https://claude.com/customers/caylent)
