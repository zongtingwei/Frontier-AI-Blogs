---
article_id: 8a0b862e625274db49f9
source_content_hash: 67b3f5214b145c8c8410b09d4993b01284e371b2f4af176d25d7edc0ca11bc12
source_summary_hash: 848b6261fee90b243436826ca0cfd68d04826b116107c131b1d05c4d3a77c5db
generated_at: '2026-12-13T12:42:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: more than 100 merged pull requests per day, a volume that Schäfer noted
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:34+00:00'
  input_hash: 3d423e8eac6b78feaee8bbd665008a57e20221cdf93dade5aea2db05040fb31c
---

# How Delivery Hero's agent merges 100+ pull requests a day with Claude

A case-study blog describes how Delivery Hero built a unified AI platform on Claude via Google Cloud, using a LiteLLM proxy to give thousands of engineers model choice, and an autonomous software delivery agent called Herogen with Claude Opus 4.5 as the primary coding model. The company reports Herogen merges more than 100 PRs per day (about 9% of all PRs) with an 85% ticket success rate, most requiring zero to one developer interaction, and that cross-repository changes across hundreds of codebases now take minutes instead of days. Changes are first reviewed by a panel of Claude and Gemini agent reviewers before final human sign-off.

## Practical use

Shows how a large distributed engineering organization standardizes AI model access across a multi-cloud tooling environment, and details an autonomous coding agent's architecture for Jira ticket intake, coding, testing, and PR submission, including multi-model cross-review—useful as a reference for enterprise agent workflows.

## Evidence and limitations

The metrics are company-reported customer case-study figures, not independently audited, and results are tied to Delivery Hero's specific codebases and workflows, so they may not replicate elsewhere. Targets such as having agents complete one-fifth of PRs by 2026 are plans, not achieved results.

[Source](https://claude.com/customers/delivery-hero)
