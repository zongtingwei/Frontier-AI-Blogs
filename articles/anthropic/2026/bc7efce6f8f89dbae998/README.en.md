# Building agents with Agent Skills: Equipping agents for specialized work

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

The blog explains the design philosophy behind Agent Skills: folders containing SKILL.md, scripts, and reference files that package domain knowledge and workflows so a general-purpose agent can load specialized capabilities on demand. The core mechanism is progressive disclosure—at runtime only about 100 tokens of metadata are loaded, with full instructions and resources read only after triggering, avoiding context window bloat. The article compares Skills with MCP, prompts, and traditional tools, and gives a five-step creation flow from writing SKILL.md to adding scripts and installation testing.

## Practical use

Useful for understanding how to package repetitive team workflows (such as financial modeling or slide templates) into reusable skills; the SKILL.md field specifications, three-tier loading mechanism, and install paths (e.g., ~/.claude/skills/) can directly guide skill authoring.

## Evidence and limitations

The content is an official Anthropic product introduction with author-reported ecosystem figures (e.g., ~1 million skills published and 2.8 million installs as of September 2026); mentioned future trends and ecosystem scale are official claims without third-party verification.

[Source](https://claude.com/resources/articles/building-agents-with-skills-equipping-agents-for-specialized-work)
