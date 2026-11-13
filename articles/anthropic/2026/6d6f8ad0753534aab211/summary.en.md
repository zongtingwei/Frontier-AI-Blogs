---
article_id: 6d6f8ad0753534aab211
source_content_hash: 542cfec8d2fb023d264bc204330a86f08bd0eaa8b2ab3bfcd024264bee6df719
source_summary_hash: eb4b710c072ae22124f201dd6d12d0bc165a72b3326388bd7e795a249782f0c8
generated_at: '2026-11-13T10:47:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we did move most of the reading to machines, optimized for human time
  and attention
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: b2961cef2b159e634d2f0799f3cb8a86e910ac4f294cc5c57fb4977ce86df786
---

# How the Claude Code team does code review

The Claude Code team shifts review earlier, offloading much code reading to agent self-checks, independent review, security checks, and CI, then configures human approval by change risk, using staged releases and fast rollbacks to limit impact. The team reports that from June to September the number of merged PRs more than doubled and the proportion requiring rollback fell by over 40%. Historical incidents are converted into daily evaluations, and false-positive feedback, review-round caps, and incremental re-review curb repetitive agent edits, while humans retain architectural judgment and accountability for outcomes.

## Practical use

A reference review process for high-output coding-agent teams, especially for designing risk-tiered approvals, review-convergence mechanisms, and quality metrics that track both human effort and rollback rates.

## Evidence and limitations

The data come from internal practice and do not prove the process changes alone caused the quality improvements. At the time there was no mechanism to automatically tighten approvals based on incident metrics, and no formal team knowledge-transfer process had been established.

[Source](https://claude.dev/blog/solving-code-review-at-anthropic)
