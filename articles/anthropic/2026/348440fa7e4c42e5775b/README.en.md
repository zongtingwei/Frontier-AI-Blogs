# Ask about your VS Code terminal

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-13

In the VS Code extension, Claude can now read recent commands and their output from the integrated terminal, as well as files currently open in tabs, letting users ask things like "why did my build fail" in the chat panel without copying error messages. In Auto (default), Plan, or Bypass permission modes, Claude may query without asking; in Manual or Accept edits modes it asks first. Permission rules can require approval for every query, or access to terminal commands, open tabs, or both can be disabled.

## Practical use

Helps developers using the VS Code extension quickly understand the scope of this read capability, how behavior differs across permission modes, and how to control or disable terminal and tab access via permission rules.

## Evidence and limitations

Not available in some environments, including when using third-party providers or when telemetry is disabled. Behavior reflects the changelog as of the blog's publication date.

[Source](https://claude.com/changelog/vs-code-reads-terminal-and-tabs)
