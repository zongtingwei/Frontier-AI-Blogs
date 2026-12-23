# The experimental advisor in Claude Code turns off in January

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

Per the official changelog, the experimental advisor feature will be turned off by default starting January 5, 2027 in the Claude Code CLI, Claude Desktop, and VS Code, for Claude Code used via Anthropic's own API and apps (except Claude Enterprise on AWS Marketplace). The stated reason is that improved model capability means most tasks no longer need input from a second model; when stronger-model review is still needed, Claude can invoke that model as a subagent. Before the cutoff, users can re-enable the advisor via an environment variable, and once enabled its calls count against plan usage limits or are billed per plan.

## Practical use

Helps Claude Code developers learn the advisor shutdown timeline and scope so they can switch to the subagent approach or set the environment variable ahead of time if they rely on the feature.

## Evidence and limitations

The information comes only from the changelog and is an officially planned change; the environment-variable re-enable was a temporary measure offered at the time, and advisor billing varies by plan and advisor model.

[Source](https://claude.com/changelog/claude-code-advisor-turns-off-by-default)
