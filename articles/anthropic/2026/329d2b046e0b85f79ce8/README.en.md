# Formal proof and safety-control experiment with a 1,000-agent Claude Fable 5.2 team

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

The official report states that 1,000 agents running an early version of Claude Fable 5.2 reproduced a formal proof of Fermat's Last Theorem in 28.7 hours, using one-third the output tokens and producing a proof one-seventh the length of the previous experiment's. The team coordinated work and submitted results through Git and a shared Postgres database, recursively dividing the hardest parts into 2,418 tasks; the final proof passed Lean verification. The experiment used a sandbox without network access, real-time action monitoring, and offline review, with none of more than one million tool calls reaching the blocking threshold.

## Practical use

The experiment offers concrete design references for large-scale agent collaboration: database-based task claiming and progress sharing, recursive task trees for decomposing difficult problems, and isolated sandboxes, least-privilege access, and monitoring to constrain execution.

## Evidence and limitations

This was a single exploratory experiment reported by the company, supplied with 60 statements to prove, hints outlining a classical proof strategy, and 47 lemmas already proved in an earlier formalization; it does not demonstrate discovering a mathematical proof from scratch or validate general capabilities. The run used only real-time action monitoring, with chain-of-thought monitoring added afterward; the absence of blocked actions does not prove safety, and the efficiency gains cannot be attributed solely to model improvements.

[Source](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
