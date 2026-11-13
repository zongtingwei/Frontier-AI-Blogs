# Skills explained: How Skills compares to prompts, Projects, MCP, and subagents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

The article divides Claude's workflow components into five categories: Skills store reusable procedural knowledge; prompts provide immediate instructions; Projects hold project context; subagents execute tasks independently; and MCP connects external tools and data. Skills load progressively, reading metadata first and then loading full instructions, scripts, and resources on demand. A competitive-research example shows how the components combine, and the article suggests codifying repeatedly used cross-conversation procedures into Skills.

## Practical use

Helps developers distinguish the responsibilities of knowledge reuse, project context, tool connection, and task isolation, reducing repeated prompting and confusion over component choice.

## Evidence and limitations

This is a functional and design description of the Claude ecosystem at the time; plans, context capacity, and access points are version-dependent. The example explains composition but offers no controlled validation of reliability or efficiency.

[Source](https://claude.com/resources/articles/skills-explained)
