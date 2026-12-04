---
article_id: 89ccbee91af879d969fc
source_content_hash: 8f7896cb20b9c3773d0ceeb2bfb56a9bd77f97d493e9e831001b5b1d8ad8994e
source_summary_hash: b8441e03c317316638ee6ade986da308923d4bcaada632a91cd0988057d7d486
generated_at: '2026-12-04T12:17:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: a lead agent breaks the job into pieces and hands each one
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:34+00:00'
  input_hash: 5fa86cfeaf64865be398ddfb182d42354e8e65683bcbb0528a88c669cbf68b57
---

# Claude Managed Agents adds multi-agent delegation and outcome grading

The blog says two features were in public beta under the managed-agents-2026-04-01 beta header. Multiagent orchestration lets a lead agent divide a job and assign pieces to specialists with their own models, prompts, and tools; specialists work in parallel on a shared filesystem, with per-agent activity traceable in the Claude Console. Outcomes uses a user-written success rubric, a separate grader in its own context window, requested changes, and another agent pass. Webhooks can also notify users when an outcome run is complete.

## Practical use

It supports workflows with parallel specialist delegation, auditable execution traces, and rubric-driven iteration.

## Evidence and limitations

These features were only in public beta at the time; the source provides no evaluations of quality, cost, speed, or grader reliability.

[Source](https://claude.com/changelog/managed-agents-multiagent-outcomes)
