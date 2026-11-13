# How the Claude Code team does code review

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-15

The Claude Code team shifts review earlier, offloading much code reading to agent self-checks, independent review, security checks, and CI, then configures human approval by change risk, using staged releases and fast rollbacks to limit impact. The team reports that from June to September the number of merged PRs more than doubled and the proportion requiring rollback fell by over 40%. Historical incidents are converted into daily evaluations, and false-positive feedback, review-round caps, and incremental re-review curb repetitive agent edits, while humans retain architectural judgment and accountability for outcomes.

## Practical use

A reference review process for high-output coding-agent teams, especially for designing risk-tiered approvals, review-convergence mechanisms, and quality metrics that track both human effort and rollback rates.

## Evidence and limitations

The data come from internal practice and do not prove the process changes alone caused the quality improvements. At the time there was no mechanism to automatically tighten approvals based on incident metrics, and no formal team knowledge-transfer process had been established.

[Source](https://claude.dev/blog/solving-code-review-at-anthropic)
