---
article_id: 9a0aa0e71b450c03e243
source_content_hash: 46df13025d4329ee1ddfa85a3351d966faf9d6b84d5918bd9b723299e4569546
source_summary_hash: b58e17b17e0feb4266e476acf46ef054591914af3c1e87399262d3f7dafb206e
generated_at: '2026-11-18T03:11:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the vast majority of our code (~90%) is written and
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:12:07+00:00'
  input_hash: be543c4a0c4ddba7079cb8183ae822ec5880c84475b82372d10f8bb7deedeca7
---

# How the Claude Code team thinks about verification

The blog explains how the Claude Code team uses verification loops that let agents self-check with evidence, in a context where roughly 90% of the code is written and reviewed by Claude. It details tradeoffs among three test types: end-to-end tests (running real systems with CDP, simulators, etc.), property tests (generating edge-case inputs with libraries like fast-check and Hypothesis), and differential tests (comparing old and new system outputs during migrations). It also covers team practices: a verify skill, a 39-item reliability checklist, REVIEW.md, commit verification markers and gates, and evaluating the review system using regression rates and incident replay.

## Practical use

Readers can directly adopt its principles for choosing test types and pipeline configuration, such as putting verification rules on branches that cannot be modified, running cheap checks first, and using failure-round counts to decide when to bring in humans—useful for building multi-agent parallel development workflows.

## Evidence and limitations

Internal figures (e.g., ~90% of code reviewed by Claude, a 10-point success-rate improvement) are officially self-reported without independent evaluation. The experience comes from the Claude Code team's own repos and workflows, so adapting it to other teams requires further customization.

[Source](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
