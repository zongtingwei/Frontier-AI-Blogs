# Claude Code Goal Command Runs Until a Condition Is Met

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-11

The post announced that /goal accepted a completion condition, such as all tests passing, and Claude Code would keep looping until that condition was met without continual user instructions. An overlay displayed elapsed time, turns, and tokens during execution. It worked in interactive sessions, with -p, and over Remote Control.

## Practical use

Users could hand off repetitive follow-up for tasks with explicit completion conditions while monitoring progress and token consumption through the overlay.

## Evidence and limitations

Users needed to define the completion condition explicitly; the post described command behavior but gave no task success rates, supported-task boundaries, or resource limits.

[Source](https://claude.com/changelog/claude-code-goal-command)
