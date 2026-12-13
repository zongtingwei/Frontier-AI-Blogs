# Lessons from building Claude Code: Prompt caching is everything

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-30

The Claude Code team describes how they built their harness around prompt caching: ordering prompt content from static to dynamic (static system prompt and tools, CLAUDE.md, session context, conversation messages) to maximize prefix hits; delivering updates via system-reminder appended to the next message instead of modifying the system prompt; and keeping the tool set stable using EnterPlanMode/ExitPlanMode tools and defer_loading stubs. Compaction reuses the parent session's system prompt, tool definitions, and history, appending only the compaction prompt as a new user message to hit the cached prefix.

## Practical use

Offers concrete cache-optimization patterns for developers building long-running agents: prefix-ordering principles, avoiding mid-session model or tool changes, using subagents for model switching, and treating cache hit rate as a monitoring metric (the team handles cache invalidations as incidents). It notes these patterns are built into the API's compaction feature.

## Evidence and limitations

The lessons come from Claude Code's practice on the Anthropic API and its prefix-matching caching mechanism; cache hit and cost claims are team-reported with no specific figures given, and product/docs availability should be checked against official documentation.

[Source](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything)
