# How Notion ships and scales agents with Claude Managed Agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

A Q&A case study between Anthropic and Notion product manager Eric Liu. Notion launched External Agents on Claude Managed Agents, and within three weeks users created roughly 18,000 Claude agents executing about 140,000 steps, with 90% of conversation turns being automations triggered by pages, Slack messages, or scheduled tasks rather than direct chat. Notion reports that Managed Agents' infrastructure, sandboxing, and GitHub endpoints eliminated work it would otherwise have built itself, that a skills marketplace lets agents maintain their own skill libraries, and that prompt caching cut costs by about 90%.

## Practical use

Shows how an enterprise collaboration platform integrates third-party model capabilities through branded Claude agents, with concrete practices for agent permission management, trigger-based automation, and human approval workflows — useful reference for designing multi-agent collaboration and skill maintenance mechanisms.

## Evidence and limitations

Content comes from an official Anthropic customer case study Q&A; figures like the 18,000 agents and the 90% cost reduction are self-reported by Notion and not independently verified. It mainly reflects usage in the early post-launch period and does not guarantee results.

[Source](https://claude.com/customers/notion-qa)
