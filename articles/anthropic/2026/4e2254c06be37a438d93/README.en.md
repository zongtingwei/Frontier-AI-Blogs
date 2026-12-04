# Claude Code Can Block Writes Outside Working Directories

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-30

The changelog said Claude Code's Write, Edit, and NotebookEdit tools could refuse paths outside working directories in every permission mode. Setting permissions.blockWritesOutsideWorkingDirectories kept those three tools inside the project, and a matching setting already existed for reads. The feature required Claude Code 2.1.314 or later, and organizations could deploy it through managed settings.

## Practical use

Project administrators could use the setting to tighten write boundaries for the three file-editing tools and deploy a consistent configuration through managed settings.

## Evidence and limitations

The restriction did not cover shell commands, MCP tools, or hooks. Sandboxing was needed to limit where shell commands wrote, so this option alone did not isolate every possible write path.

[Source](https://claude.com/changelog/claude-code-block-outside-edits)
