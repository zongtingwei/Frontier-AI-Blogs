# Using CLAUDE.md Files: Customizing Claude Code for Your Codebase

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-25

This post explains the CLAUDE.md configuration file, which can be placed in a repo root, parent directory, or home directory to give Claude persistent context about project structure, coding conventions, common commands, and testing requirements. It covers generating an initial file with the /init command, accumulating frequent instructions with the # key, organizing content as a project map, custom tool notes, and standard workflows, plus tips like /clear for context cleanup, subagents for isolating task phases, and custom slash commands in .claude/commands/. The official guidance is to keep the file concise, avoid storing secrets or sensitive information, and iterate as the project evolves.

## Practical use

Gives Claude Code developers a copyable configuration template and examples (project summary, directory tree, MCP tool rules, workflow instructions, a performance-review custom command), reducing repeated project explanations and improving consistency of AI-assisted coding.

## Evidence and limitations

Content reflects the official blog guidance at the time; actual features (/init, /clear, subagents, custom commands) depend on the current Claude Code version. The example configs (Slack MCP rate limits, performance checklists) are illustrative only, and no quantitative effect data is provided.

[Source](https://claude.com/resources/articles/using-claude-md-files)
