---
article_id: 94ee28b93f9d2d830319
source_content_hash: ca10625da9a06bbe8c1e1612cfae28cfd45cfb70a71df53b97f280ff7824bae5
source_summary_hash: 742bb779f79c98e22c5dad5b832cf2a7aaaf08c8565d369bc3b2078b17f749a0
generated_at: '2026-12-18T01:58:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: replay a proposed detection change against seven months of production
  telemetry in under an hour
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:26+00:00'
  input_hash: ca23980a7120d89368a9d59f026eb9f3f2254abb12f3848ec034546aa76aa4eb
---

# How Block is building AI-powered security with OpenAI technology

Block (parent of Square, Cash App, and Afterpay) describes using OpenAI systems, including Defense Factory and Daybreak, across its security team for vulnerability discovery, detection, and response. Detection changes can be replayed against seven months of production telemetry in under an hour; a red-team exercise saw patch suggestions generated about 18 minutes after a high-level vulnerability was submitted; automated triage returns roughly 600 hours of false-positive work per quarter and completes about 1,100 analyst-hours of alert investigation. Triage throughput rose 50%, intel gathering and investigation grew 50%, and autonomous hunting was added. Examples include a routine laptop alert expanded into a campaign response via identity-log correlation, and a red-team chain from SQL injection through privilege escalation to lateral movement in about two hours; results remain human-verified, models are chosen per task, and human takeover plus agent cross-checks are kept.

## Practical use

Shows concrete workflows and quantified benefits for AI in detection tuning, false-positive triage, end-to-end attack path reasoning, and patch suggestions, with transferable practices like per-task model selection, human takeover hooks, and benchmark evaluation.

## Evidence and limitations

The figures are Block's self-reported results based on internal benchmarks and a recent red-team exercise, not third-party evaluations; the company notes AI results need human verification and it expands to more sensitive systems gradually. The two-hour attack chain and 18-minute patch suggestions came from exercise conditions, so performance numbers may not generalize.

[Source](https://openai.com/index/block-ai-powered-security)
