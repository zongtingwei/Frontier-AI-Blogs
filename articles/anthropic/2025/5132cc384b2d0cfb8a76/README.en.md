# Equipping agents for the real world with Agent Skills

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-16

The blog introduces Anthropic's Agent Skills: folders that package instructions, scripts, and resources, centered on a SKILL.md file containing YAML metadata (name, description). Through three levels of progressive disclosure, the agent preloads only metadata at startup and reads the full file or attached files only when task-relevant, so bundled content is effectively unbounded by the context window. Skills can also include deterministic code Claude executes directly (such as a form-field extraction script in the PDF skill); official guidance is to start from evaluations, split files by scenario, iterate from Claude's perspective, and only install from trusted sources while auditing unfamiliar skills' code and network instructions.

## Practical use

Learn how to write SKILL.md, organize multi-level files and executable scripts, and apply the official practices for skill development, evaluation, and security auditing—directly usable for building and reviewing custom agent skills.

## Evidence and limitations

The content is Anthropic's official product design and best-practices description at the time; the description of skill triggering and loading is a design explanation rather than independent evaluation results, and actual feature availability should be confirmed in official documentation.

[Source](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
