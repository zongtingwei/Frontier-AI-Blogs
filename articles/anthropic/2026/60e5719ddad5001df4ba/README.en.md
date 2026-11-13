# Projects redesigned: from folder to conversation

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-17

The article describes the newly redesigned Projects in Claude Code, then in limited testing: users set goals and connect repositories or materials, and an orchestrator splits tasks, dispatches parallel threads, reviews outputs, and aggregates results, with users able to intervene throughout. Each thread runs in its own Claude Code cloud session, branch, and repository copy, accumulating context via shared memory, while a library stores files and artifacts. The article notes that multiple threads may consume usage faster and overlapping code still needs merge-conflict handling.

## Practical use

Provides organizational reference for cross-repository migration, parallel performance work, and long-running development tasks, and helps evaluate the arrangement of shared context, thread isolation, and human review.

## Evidence and limitations

At announcement, testing was limited to eligible Pro and Max users; local execution and broader plan support were future plans, and no success-rate or efficiency comparison benchmarks are provided.

[Source](https://claude.com/resources/articles/projects-redesigned)
