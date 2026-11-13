# Effective harnesses for long-running agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-26

Addressing coding agents losing progress across context windows, taking on too much at once, or prematurely declaring completion, the article proposes a two-phase framework of initialization and follow-up coding. The first session establishes a feature list, startup scripts, a progress file, and an initial Git commit; subsequent sessions advance features one by one and leave structured handoff records. The team emphasizes checking existing features first and verifying end-to-end via a browser to reduce cases where code was modified but not actually working.

## Practical use

Concrete engineering guidance for long-task agents on persistent state, task decomposition, session handoffs, and completion verification, especially for multi-session full-stack web app development.

## Evidence and limitations

These are experimental approaches for web app development and are not proven generalizable; browser tools and visual capabilities still miss problems, and whether multi-agent architectures are superior remains undetermined.

[Source](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
