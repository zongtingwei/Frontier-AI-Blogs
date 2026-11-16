---
article_id: 96bea364c813d7e2b191
source_content_hash: 3b35cbd7b4722b41a2d7482036c59ac8e6f0c60ab42edaf5b6a7814331377c73
source_summary_hash: 72410461ecaf01da80387edf855d3a707d8c44c37af33cf3e7dfa6df0208a7f7
generated_at: '2026-11-16T11:31:01+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: human moderators can correct more than 80% of the mistakes the AI might
  otherwise have made
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:04+00:00'
  input_hash: 6e64323808f40ab245c8208630e6dc1b6f98ef5b4cf23c4264cfd1601a6767a7
---

# How AI can recognize uncertainty and defer to human review

The blog explains how AI can recognize inputs outside its training distribution through dermatology imaging and content moderation examples. The dermatology research focuses on near-out-of-distribution cases with subtle differences from known categories so that models can defer unfamiliar cases to experts; Perspective research trains the system to flag uncertain comments for prioritized human review, which reportedly enables moderators to correct more than 80% of the mistakes the AI might otherwise make. The article frames uncertainty detection, refraining from guessing, and human escalation as parts of a safety workflow.

## Practical use

The examples offer ideas for designing model abstention, unfamiliar-input detection, and human review queues, especially where errors may affect downstream decisions.

## Evidence and limitations

The result of correcting more than 80% of errors applies to the described Perspective research and cannot be generalized to all models or medical tasks. The blog does not provide quantitative dermatology detection metrics, review workloads, or complete evaluation conditions, nor does it demonstrate elimination of all risks.

[Source](https://blog.google/innovation-and-ai/technology/health/ask-a-techspert-what-does-ai-do-when-it-doesnt-know)
