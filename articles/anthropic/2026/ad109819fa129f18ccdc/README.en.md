# Auto mode for Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-24

The article introduces Claude Code auto mode, where a classifier checks potential destructiveness, sensitive-data exfiltration, or malicious code execution risk, allowing operations judged safe to continue automatically and guiding the model toward alternative paths after blocking a risky action. When blocks keep triggering, the system eventually requests user approval. The body records a research preview for Team plans with plans for wider availability, while a July 10, 2026 header update notes it is now generally available to all users.

## Practical use

Helps developers and admins understand the purpose of this permission mode, how to enable and disable it, and the invocation cost and latency trade-offs when reducing approval interruptions.

## Evidence and limitations

The body and header update reflect different release stages; the classifier may miss dangerous actions or block benign ones, the article still recommends isolated environments, and no quantitative safety evaluation is given.

[Source](https://claude.com/resources/articles/auto-mode)
