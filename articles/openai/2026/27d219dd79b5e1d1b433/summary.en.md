---
article_id: 27d219dd79b5e1d1b433
source_content_hash: d048acc38d154f98aa02c88b3d625d8b64c9865d490654d47bfccf9165fa2c28
source_summary_hash: ae076acd351715ea6303f987a66a895c30fab2d0ea741c899f2aa3cade8445d7
generated_at: '2026-11-13T10:49:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: They reconstructed pull requests that had contributed to incidents,
  ran Codex against each one
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:44+00:00'
  input_hash: d335ddd310b8c346d2b423d5fcbbdbe16368f095aeda1905a3aa7f11489d16af
---

# Datadog uses Codex for system-level code review

Datadog integrated Codex into real pull-request review to identify cross-module dependencies, cross-service test gaps, and API contract risks beyond code diffs. The team replayed historical pull requests that had contributed to incidents, and incident owners judged that in more than 10 cases—about 22% of incidents examined—Codex's feedback would have been helpful. The article says over 1,000 engineers were using it regularly at the time, as a complement to human review.

## Practical use

Provides a concrete method for evaluating code-review tools via historical incident replay, shifting evaluation focus from comment counts and time savings to system-level risk identification.

## Evidence and limitations

The 22% figure comes from historical replay and engineers' counterfactual judgments, not the actual post-deployment reduction in incidents. The article gives no full sample composition, control design, or formal long-term efficiency statistics.

[Source](https://openai.com/index/datadog)
