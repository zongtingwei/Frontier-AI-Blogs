# Lessons from building Claude Code: How we use skills

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-03

The blog shares Anthropic's experience using hundreds of skills at scale in Claude Code. It categorizes internal skills into nine classes (library usage, validation, data queries, workflow automation, scaffolding, code quality, deployment/ops, debugging, routine maintenance), noting validation skills have the biggest impact on output quality. Writing tips include highlighting gotchas, using folder structure for progressive disclosure, writing descriptions that state trigger conditions, empowering the model with scripts and hooks, and storing user configuration in config.json.

## Practical use

Helps developers design and organize Claude Code skills: a nine-category framework for finding gaps in a skill library, plus concrete writing and sharing practices (in-repo sharing vs plugin marketplace, logging usage with a PreToolUse hook). Readers can reference internal examples like signup-flow-driver and babysit-pr to design their own skills.

## Evidence and limitations

The content reflects Anthropic internal team practice at the time and is an experience report rather than controlled experimental findings. The nine categories are the authors' reference framework, not a definitive standard, and skills best practices are still evolving, so some configuration options and doc links may change with versions.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills)
