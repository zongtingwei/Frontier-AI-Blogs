# Fix software bugs faster with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-28

The blog outlines two ways to debug with Claude: pasting stack traces and logs into Claude.ai for quick error analysis and hypothesis generation, or using the Claude Code command-line tool to autonomously explore codebases, trace issues across files, propose fixes, generate and run tests, then commit changes and open PRs. It provides example prompts and installation commands, and reports that Ramp generated over 1 million lines of AI-suggested code in 30 days with Claude Code, cut incident triage time by 80%, and achieved 50% weekly active usage among engineering teams.

## Practical use

Developers can get started directly from the article's example prompts: use Claude.ai for first-pass error pattern analysis and log interpretation, and Claude Code for multi-file investigations, test verification, and release workflows. The listed install and startup commands can be copied and used as-is.

## Evidence and limitations

This is an official Anthropic product article; the efficiency gains (such as the 80% reduction in incident triage time) are self-reported by the Ramp team and not independently verified. Claims like 'debugging time reduced from hours to minutes' are the blog's characterization, and actual results depend on project and issue complexity; Claude Code requires npm installation plus a Claude API key or subscription.

[Source](https://claude.com/resources/articles/fix-software-bugs-faster-with-claude)
