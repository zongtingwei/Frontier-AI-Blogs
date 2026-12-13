# Vapi turns natural language into production voice agents with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The post describes how Vapi built Composer, an assistant that lets users create, configure, and debug voice AI agents through natural-language conversation, using Claude and the Claude Agent SDK. The team chose Claude after comparison testing, citing reliable function calling and consistent outputs, and shipped Composer to general availability in 2.5 months with a 5-person team. Company-reported metrics say Composer users are nearly 3x more likely to reach 100 call minutes, recover from a failed first call 3x more often, and that natural-language onboarding doubled initial activation (10 call minutes).

## Practical use

Shows how an enterprise platform builds a production agent with the Claude Agent SDK, including multi-model comparison methodology, modular architecture (runtime router, tool directory, tool search), and activation-rate-based impact evaluation.

## Evidence and limitations

Data come from Anthropic's official customer story and Vapi self-reported metrics; results are observational comparisons against non-Composer users without stated controls for self-selection bias, and the reliability assessment is Vapi's own testing with no third-party validation.

[Source](https://claude.com/customers/vapi)
