# How eSentire runs expert-level threat investigations at scale with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The blog describes how MDR provider eSentire's Atlas platform runs Claude Opus 4.6 via Amazon Bedrock and the Agent SDK, using a multi-agent architecture to automate threat investigations that average 44 tool calls each, correlating signals across endpoint, identity, network, and cloud telemetry. Company-reported 12-month production figures include 120,000+ autonomous investigations, 99.96% of ransomware contained before file encryption, over 90% agreement with senior SOC analyst verdicts (based on 500+ adjudicated samples), a 41% increase in confirmed attacks detected per customer, and an 11% drop in total alert volume. Senior analysts still review every critical finding and retain responsibility for containment decisions and remediation strategy.

## Practical use

Shows how to deploy agentic investigation in real security operations, including multi-agent workflow design, expert-aligned continuous production evaluation, and evaluating security LLMs on realistic open-ended scenarios instead of saturated benchmarks.

## Evidence and limitations

The data are eSentire's self-reported results from its specific production environment, not independently verified; the analyst agreement rate is based on sampled adjudications, and metrics like containment rate and detection lift depend on internal definitions and may not replicate across all deployments.

[Source](https://claude.com/customers/esentire)
