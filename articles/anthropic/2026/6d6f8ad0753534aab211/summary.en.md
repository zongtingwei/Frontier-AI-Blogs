---
article_id: 6d6f8ad0753534aab211
source_content_hash: 68da0b4f28d0283f7e9b57c83238eb295e3cbb084652a6d9d987c51952be5e42
source_summary_hash: 77d4aeb90ee61511dc37c328c3a55a7ab533d26d4ff7381935d73905b3f457f7
generated_at: '2026-12-13T12:40:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: merged pull requests to Claude Code's codebase more than doubled while
  the share that had to be reverted fell
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:10+00:00'
  input_hash: e99d6a11cfedc2441055b73bd061094ea0dd0337042df2a3bd229d0b82ccb0d9
---

# How the Claude Code team does code review

This post describes how the Claude Code team handles code review when agents generate much of the code. Review is shifted into continuous, multi-layered automated checks, including Claude-based code review, multi-agent voting to validate findings, security review, CI, and risk-tiered human approval. From June to September, merged PRs more than doubled while revert share fell over 40%; the team also addresses non-convergent reviews and noise by turning past incidents into evals, capping review rounds, and limiting duplicate findings.

## Practical use

Shows concrete design of an AI-heavy code review workflow: risk-tiering rules, how to write CLAUDE.md and REVIEW.md, convergence controls, and a copyable step-by-step rollout checklist useful for teams letting agents open PRs.

## Evidence and limitations

The data are self-reported statistics from Anthropic's internal repos (PR counts, revert rate, 59% duplicate findings share), and the workflow depends on Claude Code's own toolchain and high-coverage automation infrastructure, making equivalent results hard for ordinary teams to replicate. Product availability is as of blog publication.

[Source](https://claude.dev/blog/solving-code-review-at-anthropic)
