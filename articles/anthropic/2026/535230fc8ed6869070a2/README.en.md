# Best practices for using Claude Opus 4.7 with Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-16

Addressing Opus 4.7's higher reasoning and token consumption in interactive coding, the article recommends stating intent, constraints, acceptance criteria, and file locations in the first turn, and batching follow-up questions. Anthropic recommended xhigh for most agentic coding tasks at the time, adjusting tiers by cost and difficulty; the model uses adaptive thinking with no fixed thinking budget, and defaults to fewer tool calls and subagent delegation, so usage conditions should be stated explicitly when needed.

## Practical use

A tuning reference for upgrading Claude Code workflows, helping refine task descriptions, choose reasoning tiers, and specify tool use, parallel delegation, and response style requirements.

## Evidence and limitations

The recommendations are official experience for this specific version, without full quantitative comparisons of settings; reducing thinking may hurt accuracy on hard steps, and max can show diminishing returns and overthinking.

[Source](https://claude.com/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code)
