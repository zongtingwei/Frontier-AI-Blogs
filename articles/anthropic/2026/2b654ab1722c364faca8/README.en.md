# Seeing like an agent: how we design tools in Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

Anthropic's Claude Code team designs agent tools starting from the model's own capabilities, using examples such as AskUserQuestion, TodoWrite, Task, Grep, and Agent Skills to explain when tools are added, replaced, or removed. The post notes that as models like Opus 4.5 improve, tools that once helped the model can become constraints and require ongoing re-evaluation. It also covers progressive disclosure and a Claude Code Guide subagent that searches documentation in its own context, keeping the main agent's context clean.

## Practical use

Gives developers building agents concrete tool design lessons: when to offer one general tool instead of several specialized ones, how to iterate on tools by reading model output, how to extend capability via progressive disclosure without adding tools, and a warning to revisit old tool assumptions as models upgrade.

## Evidence and limitations

The content is the Anthropic team's own experience from developing Claude Code; claims about tool effectiveness, such as Claude tending to call a tool or producing good output, are team-reported observations without independent evaluation. The authors acknowledge the Claude Code Guide approach still has shortcomings, such as Claude sometimes confusing configuration questions.

[Source](https://claude.dev/blog/seeing-like-an-agent)
