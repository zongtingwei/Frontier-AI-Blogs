# Datadog uses Codex for system-level code review

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-09

Datadog integrated Codex into real pull-request review to identify cross-module dependencies, cross-service test gaps, and API contract risks beyond code diffs. The team replayed historical pull requests that had contributed to incidents, and incident owners judged that in more than 10 cases—about 22% of incidents examined—Codex's feedback would have been helpful. The article says over 1,000 engineers were using it regularly at the time, as a complement to human review.

## Practical use

Provides a concrete method for evaluating code-review tools via historical incident replay, shifting evaluation focus from comment counts and time savings to system-level risk identification.

## Evidence and limitations

The 22% figure comes from historical replay and engineers' counterfactual judgments, not the actual post-deployment reduction in incidents. The article gives no full sample composition, control design, or formal long-term efficiency statistics.

[Source](https://openai.com/index/datadog)
