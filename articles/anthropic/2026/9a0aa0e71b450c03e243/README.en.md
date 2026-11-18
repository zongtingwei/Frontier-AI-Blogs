# How the Claude Code team thinks about verification

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

The blog explains how the Claude Code team uses verification loops that let agents self-check with evidence, in a context where roughly 90% of the code is written and reviewed by Claude. It details tradeoffs among three test types: end-to-end tests (running real systems with CDP, simulators, etc.), property tests (generating edge-case inputs with libraries like fast-check and Hypothesis), and differential tests (comparing old and new system outputs during migrations). It also covers team practices: a verify skill, a 39-item reliability checklist, REVIEW.md, commit verification markers and gates, and evaluating the review system using regression rates and incident replay.

## Practical use

Readers can directly adopt its principles for choosing test types and pipeline configuration, such as putting verification rules on branches that cannot be modified, running cheap checks first, and using failure-round counts to decide when to bring in humans—useful for building multi-agent parallel development workflows.

## Evidence and limitations

Internal figures (e.g., ~90% of code reviewed by Claude, a 10-point success-rate improvement) are officially self-reported without independent evaluation. The experience comes from the Claude Code team's own repos and workflows, so adapting it to other teams requires further customization.

[Source](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
