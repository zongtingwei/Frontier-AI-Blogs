---
article_id: 6082ca4d94ff35bf8692
source_content_hash: 3bc6e5b395ca1e3427b5d5b7f0c12aff792301582cf3226e957377d979de2dab
source_summary_hash: 5e370d985e922c4022f56fc7147f4af1697e5564f86532d600f28cb1706371fe
generated_at: '2026-12-13T12:43:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: more agent sessions are now kicked off by automations than by humans
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:41+00:00'
  input_hash: 338f9dec7c61c6c2de38602108b9b63b683c988944c11c607f310dea49c3305b
---

# Office Hours: Building for the model that doesn't exist yet

This is a transcript of Anthropic's Office Hours interview, in which Boris Cherny speaks with Ramp's CTO Rahul Sengottuvelu and Staff Software Engineer Austin Ray. Ramp describes its agent practices: the Inspect agent can connect to tools like GitHub, Linear, Slack, and Datadog to handle support tickets and fix issues, and more sessions are now triggered by automations than by humans; the blog covers their On-call Assistant, which has run on every incident since late February or March and produces root-cause analyses. Boris shares how dynamic workflows cut CI time from an 18-minute P50 to a 6-minute P50, and the group discusses the difference between loops and dynamic workflows, least-privilege guardrails, and the philosophy of building for models three to six months out rather than for current models.

## Practical use

Offers concrete reference points for enterprises adopting coding agents: declarative prompts, read-only service keys with multi-layer guardrails, analyzing single correct traces instead of aggregate benchmarks, no personal token budgets to encourage experimentation, and a decentralized agent-building culture.

## Evidence and limitations

The content is company-reported experience and interview conversation; efficiency gains such as the CI time reduction are self-reported and independently unverified. Test results for the Fable model reflect personal usage experience rather than formal evaluation, and Ramp's internal tools (Inspect, Glass, etc.) may not generalize.

[Source](https://claude.com/customers/ramp-boris-office-hours)
