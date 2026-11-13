# A harness for every task: dynamic workflows in Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-02

The article covers Claude Code's dynamic workflows introduced at the time: the model writes JavaScript to orchestrate subagents, choosing models, independent contexts, and worktree isolation per task. The author catalogs patterns such as classification routing, parallel split-and-aggregate, adversarial verification, candidate filtering, and loop exploration, applied to debugging, research, migrations, and triage, to mitigate premature termination, self-preference, and goal drift. The piece stresses coordination cost and token overhead, recommending use for complex, high-value tasks.

## Practical use

Provides reusable patterns for multi-agent workflow design, especially separating execution from independent verification, and setting stop conditions, resource budgets, and permission isolation for repeated tasks.

## Evidence and limitations

The content is mainly the author's preliminary practical experience, with best practices still emerging; no systematic controlled evaluation is given, so multi-agent setups cannot be assumed generally superior to single agents or guaranteed to cut costs.

[Source](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
