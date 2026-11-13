# Equipping agents for the real world with Agent Skills

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-16

The article explains Agent Skills' progressive disclosure from an engineering design angle: at startup only skill names and descriptions are read, the SKILL.md body loads once a task matches, and supporting materials or scripts are read or executed as needed. Using PDF form processing as an example, the authors show how to break specialized workflows into composable resources that reduce one-time context usage, and recommend starting evaluations from representative tasks and iteratively adjusting skill structure and trigger descriptions by observing invocations.

## Practical use

Useful for skill developers on directory organization, metadata writing, division of labor between scripts and reference materials, and iterating skills based on real failure cases.

## Evidence and limitations

This is an architecture explanation and practical guidance, without systematic task success rates or cost comparisons; on-demand loading does not mean an unlimited context window, and malicious instructions, scripts, and external connections still need review.

[Source](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
