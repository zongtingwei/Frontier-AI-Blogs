# Using Claude Code: Spending your effort

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-25

Combining the author's app-building experiments with internal Terminal-Bench 3.0 evaluations, the article explains how effort affects compute spent, autonomous judgment, and verification depth. The author found higher effort typically increases edge-case testing and yields clearer gains on safety and hardware tasks, but does not necessarily fix wrong solution approaches; with sufficiently clear requirements, implementations across settings converge. The recommendation: clarify requirements first, implement and iterate at low effort, verify at high effort, and choose settings based on user involvement and task difficulty.

## Practical use

Gives developers an actionable process for balancing interactivity, cost, and verification quality, especially for staging quick implementation and deep review as separate phases.

## Evidence and limitations

The build examples are small personal experiments; benchmarks used only 5 attempts per problem, Fable 5.1 had production safety interventions disabled, and safety problems had no network access, so results cannot be directly compared to public leaderboards or generalized to normal product behavior.

[Source](https://claude.dev/blog/spending-your-effort)
