---
article_id: 94ee28b93f9d2d830319
source_content_hash: 4d3df758ca5c90ddb1bec9e59b9e30071d5fe3019ea9f22a7d8148f82596b6c4
source_summary_hash: 196d8b158a74117817afef6699bc76a8682fd56922cd6681665753f978badb10
generated_at: '2026-11-13T10:45:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Projects like reviewing a software bug or parsing a log would take
  days or weeks to complete.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:45+00:00'
  input_hash: 6ab0bb3011b31fa3a6f2fbef7dc9e0a3145433454c4ab08306c5906c7706f69a
---

# How Block is building AI-powered security with OpenAI technology

The article describes Block using AI systems including OpenAI Daybreak for vulnerability discovery, alert investigation, detection tuning, and remediation suggestions, managing risk via model role separation, cross-checking, and human review. Block reports it can replay detection changes against seven months of telemetry within an hour, and a recent red team exercise took 18 minutes from submitting a vulnerability description to generating patch suggestions. It says false-positive triage frees roughly 600 analyst hours per quarter, though humans remain involved in patch validation and code deployment.

## Practical use

Gives security teams a process reference covering evidence retention, cross-log investigation, and patch validation, plus practices for selecting models per task and setting human handoff points.

## Evidence and limitations

Efficiency figures come from a company case study without independent evaluation or full statistical methodology. Generated patch suggestions are not verified or deployed fixes, and red team exercise results may not represent all production scenarios.

[Source](https://openai.com/index/block-ai-powered-security)
