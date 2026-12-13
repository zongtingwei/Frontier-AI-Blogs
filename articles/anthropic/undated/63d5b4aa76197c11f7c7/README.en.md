# Bolt builds an autonomous design system agent on the Claude Agent SDK

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

StackBlitz describes how its vibe coding tool Bolt built a design system agent on the Claude Agent SDK. The agent aggregates a company's Storybook instances, GitHub repos, npm packages, Figma tokens, and documentation into a unified design system representation, using Claude Opus 4.7 for continuous reasoning. Design system generation averages about 53 minutes, after which each on-brand prototype takes about 5 minutes and needs only minor engineer rework before launch; the company reports over 10,000 users have uploaded design systems and the Agent SDK achieves roughly 90% cache efficiency.

## Practical use

Shows how enterprises can use Agent SDK hooks and custom subagents to build long-running autonomous workflows, and how non-engineers can produce prototypes close to production code; useful for teams building complex agents on the Agent SDK.

## Evidence and limitations

The figures come from a StackBlitz and Anthropic customer case study and are company-reported and unverified; cache efficiency and generation times are official approximations, and real results depend on the quantity and quality of each enterprise's design system sources.

[Source](https://claude.com/customers/bolt)
