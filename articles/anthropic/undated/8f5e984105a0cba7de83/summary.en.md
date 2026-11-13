---
article_id: 8f5e984105a0cba7de83
source_content_hash: 1a1953adad97d50a5eef0a26e546afbee2b5725ae2b966b0533a35269622835a
source_summary_hash: e7d4b04afb22a551048fbd0c799b0a3ca3eb8362fe999ac9f00002841e7e435a
generated_at: '2026-11-13T10:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We rely a lot on structured output, which lets us run evals against
  deterministic results
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: c2560359c6148221391c3adac491fcf20488f6052d16481cb02ed6cc04554da8
---

# Rocket Money on building agents that fix their own code

This interview covers Rowan, a Claude-based SMS financial assistant: requests are first routed by a classifier to single-responsibility subagents, then responses are consolidated. The team hardens repeated operations into scripts and has agents diagnose and repair flows that break when websites change, then hand execution back to code. Quality control combines structured outputs, deterministic evals, request scope limits, and classification of action results, with failures and critical decisions escalated to humans.

## Practical use

Provides an architecture reference for high-reliability consumer agents: combining explicit procedures with model judgment, improving fault isolation via responsibility splitting, and designing human handoff paths for failed operations.

## Evidence and limitations

The 100% accuracy figure is a team requirement, not a verified result; absence of noticeable hallucinations among test users is an interviewee report lacking sample size and independent evaluation. Gmail free-trial tracking and an in-app entry point were not yet launched at the time, and the extent of model progress is hypothetical.

[Source](https://claude.com/customers/rocket-money-qa)
