# How Block is building AI-powered security with OpenAI technology

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

Block (parent of Square, Cash App, and Afterpay) describes using OpenAI systems, including Defense Factory and Daybreak, across its security team for vulnerability discovery, detection, and response. Detection changes can be replayed against seven months of production telemetry in under an hour; a red-team exercise saw patch suggestions generated about 18 minutes after a high-level vulnerability was submitted; automated triage returns roughly 600 hours of false-positive work per quarter and completes about 1,100 analyst-hours of alert investigation. Triage throughput rose 50%, intel gathering and investigation grew 50%, and autonomous hunting was added. Examples include a routine laptop alert expanded into a campaign response via identity-log correlation, and a red-team chain from SQL injection through privilege escalation to lateral movement in about two hours; results remain human-verified, models are chosen per task, and human takeover plus agent cross-checks are kept.

## Practical use

Shows concrete workflows and quantified benefits for AI in detection tuning, false-positive triage, end-to-end attack path reasoning, and patch suggestions, with transferable practices like per-task model selection, human takeover hooks, and benchmark evaluation.

## Evidence and limitations

The figures are Block's self-reported results based on internal benchmarks and a recent red-team exercise, not third-party evaluations; the company notes AI results need human verification and it expands to more sensitive systems gradually. The two-hour attack chain and 18-minute patch suggestions came from exercise conditions, so performance numbers may not generalize.

[Source](https://openai.com/index/block-ai-powered-security)
