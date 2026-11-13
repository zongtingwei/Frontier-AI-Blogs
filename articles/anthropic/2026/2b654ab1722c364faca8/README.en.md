# Seeing like an agent: how we design tools in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

The article recounts how the Claude Code team adjusted tools to model capabilities: the questioning feature went through attempts with plan parameters and Markdown formatting before becoming a standalone AskUserQuestion, and the to-do list was progressively replaced by a Task tool supporting dependencies and cross-agent updates. The team also moved from pre-retrieving code snippets to letting the model search actively, and controlled context load via Skills' progressive disclosure and a dedicated documentation-lookup subagent, emphasizing continuous observation of outputs and re-validation of old assumptions.

## Practical use

Offers concrete design cases for agent developers deciding when to add tools, adjust interfaces, or isolate retrieval context.

## Evidence and limitations

Conclusions come from the Claude Code team's iterative experience without unified quantitative comparisons; whether a tool works depends on model capability, task goals, and runtime environment.

[Source](https://claude.dev/blog/seeing-like-an-agent)
