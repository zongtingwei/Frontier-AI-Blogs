# How Ramp's engineering operates at hyperspeed with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Ramp integrated Claude Code into its testing frameworks, documentation generation, parallel development, and ticket workflows, and connected observability systems via MCP to aggregate incident logs and error information. The company reports over 1 million lines of AI-suggested code adopted in 30 days and roughly 50% weekly active use among engineers; early observations of the incident response tooling suggest initial triage time could be reduced by up to 80%, and other teams have tried querying Snowflake data via natural language.

## Practical use

Shows how CLI input/output, MCP, and existing test infrastructure can integrate a coding assistant into development and operations workflows, serving as a reference for internal tool integration.

## Evidence and limitations

Lines of code and usage rates do not directly indicate code quality or net productivity; the 80% figure is an early potential improvement for initial incident triage only, not a verified reduction in overall incident recovery time.

[Source](https://claude.com/customers/ramp)
