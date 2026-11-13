# New in Claude Managed Agents: dreaming, outcomes, and multiagent orchestration

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-19

The article introduces Managed Agents' dreaming, which periodically reviews sessions and memory to distill commonalities and organize memory, with automatic updates or optional user review. Outcomes let independent graders score work against rubrics and drive rework, while multiagent orchestration has a lead agent decompose tasks, dispatch specialists, and share a filesystem, with webhook notifications on completion. Official internal testing reports outcomes improved success rates on some tasks; dreaming was a research preview at the time, with outcomes, multiagent orchestration, and memory in public beta.

## Practical use

An architecture reference for teams needing cross-session experience accumulation, acceptance against explicit criteria, and parallel handling of complex work—covering memory maintenance, quality feedback, and task division.

## Evidence and limitations

The effectiveness figures come from official internal benchmarks or customer tests with limited detail and cannot be directly extrapolated to other tasks; dreaming's improvement mechanism is organizing session memory, and the article does not claim it updates model weights.

[Source](https://claude.com/resources/articles/new-in-claude-managed-agents)
