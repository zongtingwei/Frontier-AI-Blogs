# How Cresta turned CX expertise into an agent builder on the Claude Agent SDK

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-05

The article describes how Cresta built Conductor, a meta-agent powered by Claude Sonnet and Claude Opus that uses natural language to help teams build and improve customer service AI agents. Conductor gathers context, calls tools, writes and runs code, and leverages Cresta's conversation data and CX expertise to decide which workflows need deterministic rules versus flexible handling. Cresta reports that Conductor cut initial deployment time roughly in half in early use cases, and evaluates it on a fixed set of build tasks (creating agents, writing test cases, modifying existing agents, root cause analysis) across four dimensions—results, execution paths, quality, and resource consumption—rerunning the same evaluations when new models are released.

## Practical use

Shows how to layer domain knowledge and an evaluation framework on top of a general agent SDK to build production-grade agent development tools. Its evaluation framework (results, execution paths, quality, resource consumption) and practices like "initial builds are ~20% of effort, testing and optimization the remaining 80%" offer reference points for teams building and iterating on agent tools.

## Evidence and limitations

All figures are self-reported by Cresta: the halved deployment time is based only on early use cases with no independent verification, and revenue and customer information come from the company itself. The article appears on an Anthropic resources page, making it a case study rather than a third-party evaluation.

[Source](https://claude.com/resources/articles/how-cresta-turned-cx-expertise-into-an-agent-builder-on-the-claude-agent-sdk)
