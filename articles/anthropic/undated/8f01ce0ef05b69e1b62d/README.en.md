# Vanta streamlines compliance remediation with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Vanta uses Claude to generate step-by-step remediation instructions, Terraform output, or AWS CLI commands in the context of customers' cloud environments when compliance tests fail, reducing manual effort to find fixes. The company reports that in an internal evaluation focused on Terraform generation, Claude outperformed other models by about 15%, and integration took under a week from evaluation. At the time, the team had deployed an internal MCP prototype answering questions about controls and remediation, with plans to extend to public servers and developer tools.

## Practical use

Provides an implementation reference for compliance products: use existing cloud-environment information to generate targeted recommendations, select models with business-specific datasets, then connect remediation knowledge into development workflows.

## Evidence and limitations

The evaluation advantage is company-reported, with no disclosed metric definitions, sample sizes, or comparison models; generated recommendations do not equal completed remediation or passing audits, and the public MCP service was still in development.

[Source](https://claude.com/customers/vanta)
