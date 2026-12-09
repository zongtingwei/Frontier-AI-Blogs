---
article_id: 6a0d7f925498f5a449e6
source_content_hash: d3986576a736d6c7f598c9cf7e55f2c09435d484270013620f4f0ff04970da99
source_summary_hash: e1b49542d6134222e0ec3da8fb08e6602afd9fb7b18d99fd3f9744130c74e8fd
generated_at: '2026-12-09T00:50:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the rate at which we revert changes went down by about two thirds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:56+00:00'
  input_hash: 48d563658ed316d47e64a0afe0665768c2daa0a943a3997351d2ca79e782c1dd
---

# Our PRs doubled every 45 days. Here's how code review kept up.

Anthropic reports that from June to October 2026 its PR volume roughly doubled every 45 days, supported by two systems: Claude Approvals, a deterministic approval-policy system, and Code Review, optimized using an evaluation set built from 12 months of historical incidents, reverts, and public issues. Per official figures, the revert rate fell by about two-thirds, landed changes grew more than sevenfold, and by early November 96% of changes merged with one or fewer human approvals, with roughly a third receiving no human review at all. The system also includes a PR Steward tool for handling merge conflicts and test failures, plus a daily feedback loop monitoring metrics to tune the risk classifier.

## Practical use

Shows an engineering workflow that builds evaluation sets from outcome data (incidents, reverts, canary failures) and uses risk-based tiering to decide human approval levels, including nested per-folder/per-project policies, conditions for zero-human approval, and lessons on building team trust—useful for designing AI-assisted code review pipelines.

## Evidence and limitations

The data are Anthropic's self-reported internal metrics and blog figures, not independently verified; the claim that Code Review 'catches nearly 80% of real incidents' refers to its own evaluation set. Results apply to its specific codebase and product shape, and the authors note a unified cross-product risk classifier is not feasible—policies must be customized per project.

[Source](https://claude.dev/blog/our-prs-doubled-every-45-days)
