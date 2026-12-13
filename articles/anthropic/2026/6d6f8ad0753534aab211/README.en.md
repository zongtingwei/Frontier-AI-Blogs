# How the Claude Code team does code review

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-15

This post describes how the Claude Code team handles code review when agents generate much of the code. Review is shifted into continuous, multi-layered automated checks, including Claude-based code review, multi-agent voting to validate findings, security review, CI, and risk-tiered human approval. From June to September, merged PRs more than doubled while revert share fell over 40%; the team also addresses non-convergent reviews and noise by turning past incidents into evals, capping review rounds, and limiting duplicate findings.

## Practical use

Shows concrete design of an AI-heavy code review workflow: risk-tiering rules, how to write CLAUDE.md and REVIEW.md, convergence controls, and a copyable step-by-step rollout checklist useful for teams letting agents open PRs.

## Evidence and limitations

The data are self-reported statistics from Anthropic's internal repos (PR counts, revert rate, 59% duplicate findings share), and the workflow depends on Claude Code's own toolchain and high-coverage automation infrastructure, making equivalent results hard for ordinary teams to replicate. Product availability is as of blog publication.

[Source](https://claude.dev/blog/solving-code-review-at-anthropic)
