# Bolt builds autonomous design system agent on the Claude Agent SDK

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

StackBlitz built a design system agent for Bolt that aggregates Storybook, GitHub, npm, Figma tokens, and documentation, resolves conflicts to produce a unified representation, and then generates prototypes conforming to brand standards. The case uses Opus 4.7, stop hooks, and parallel sub-agents for long tasks, with company-reported first-time ingestion averaging about 53 minutes and subsequent prototypes about five minutes; more than 10,000 users have uploaded design systems and cache efficiency is roughly 90%.

## Practical use

Provides implementation ideas for integrating multi-source design materials, long-task feedback, sub-task isolation, and incremental indexing, useful for reducing the gap between prototypes and production components.

## Evidence and limitations

Timings, cache efficiency, and rework reduction come from a company case without uniform task conditions. Production delivery still requires engineers to connect business logic, and re-indexing is needed when source design systems update.

[Source](https://claude.com/customers/bolt)
