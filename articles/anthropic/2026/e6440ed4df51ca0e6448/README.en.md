# How Claude Code works in large codebases: Best practices and where to start

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-14

The article summarizes deployment experience with Claude Code in large monorepos, legacy systems, and multi-repo environments: it gathers live context by reading files, text search, and tracing references, without a prebuilt code index. It recommends a lean, layered CLAUDE.md as the foundation, combined with hooks, skills, plugins, LSP, MCP, and subagents, with tasks and test scopes bounded by directory. Organizations should assign a configuration owner, establish governance processes, and periodically prune outdated rules as models evolve.

## Practical use

Works as a deployment checklist for large engineering organizations, clarifying the distinct roles of project context, automated checks, on-demand knowledge, symbol navigation, and organizational distribution.

## Evidence and limitations

Recommendations come mainly from officially observed customer deployments, without controlled evaluations; assumptions are conventional Git and directory structures, and very large directories, unusual version control, or large binary assets require extra adaptation.

[Source](https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start)
