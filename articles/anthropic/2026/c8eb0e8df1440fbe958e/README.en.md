# Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

Claude Code is making auto mode the default for listed subscription plans, using a classifier to review tool calls and block high-risk operations, reducing per-action manual confirmations, with no classifier surcharge on those plans. In a controlled study with 1,053 paid testers, automated review caught 89% of dangerous commands versus 13.6% for human review; red-teaming, prompt-injection testing, and production session analyses are also reported. Repeated blocks fall back to human approval, and admin configuration and manual review options remain.

## Practical use

Offers concrete dimensions for evaluating agent permission modes: dangerous-operation interception, prompt-injection defense, permission fatigue, and sustained work capability, plus the role of data boundaries and hard deny rules.

## Evidence and limitations

Controlled testing does not equal real incident rates; production analysis covers only flagged sessions from permitted usage, and PR-level increments cannot establish causation. Cross-product testing was constrained by versions and browser integration, zero successful attacks does not mean zero risk, and rollout notes include later updates.

[Source](https://claude.com/resources/articles/auto-mode-default-in-claude-code)
