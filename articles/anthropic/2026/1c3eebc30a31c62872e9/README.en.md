# How Cresta turned CX expertise into an agent builder on the Claude Agent SDK

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-05

The article describes Cresta's Conductor: the Claude Agent SDK handles context gathering, tool calls, and code execution, layered with customer-experience data, business rules, and evaluation to help teams build and continuously improve agents. The team used build, modify, test-writing, and root-cause-analysis tasks, evaluating the system on outcomes, execution paths, quality, and resource consumption, and re-testing after model or framework updates. Cresta reports initial deployment time was roughly halved in early internal and partner cases.

## Practical use

A reference for industry agent platforms on architecture and evaluation: layering general execution capability with domain knowledge, making deterministic business rules explicit, and capturing experience as shareable skills.

## Evidence and limitations

The deployment speedup is company-reported from early cases, lacking sample sizes or independent controls; the article does not prove critical workflows never fail, and developers still need to keep testing and revising rules.

[Source](https://claude.com/resources/articles/how-cresta-turned-cx-expertise-into-an-agent-builder-on-the-claude-agent-sdk)
