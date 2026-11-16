---
article_id: cc46130e7a591d2a15f5
source_content_hash: 1804ebbb862fb4bf5927822b9d28bebed480b7f6829d7a9a1fa8c0a792d7987e
source_summary_hash: 524efb2cc8b1ff72ae3099663609e5eb9212a1a8c53571630bade96e314ae59f
generated_at: '2026-11-16T11:21:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We also guarantee "at-least-once" delivery with automatic retries for
  up to 24 hours.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:36+00:00'
  input_hash: cf525d716be4191f8fc60b5bae9737f653809091ba2c8f51a35cb9742c1a5f68
---

# Gemini API Webhooks replace long-running job polling with completion notifications

The blog introduced event-driven Webhooks for the Gemini API, sending HTTP POST notifications to servers when long-running tasks finished to reduce continuous polling for Deep Research, long video generation and batch processing. Google stated that the implementation followed Standard Webhooks, using signatures, event IDs and timestamps to support idempotent handling and replay protection, with at-least-once delivery and automatic retries for up to 24 hours. Configuration could use HMAC at the project level or JWKS for dynamic per-request overrides; the article included a batch-task example.

## Practical use

The example provides a reference for adding completion notifications to long-running jobs, selecting callback routes through project-level or per-request configuration, and designing signature verification and duplicate-event handling.

## Evidence and limitations

At-least-once delivery permits duplicate notifications and does not mean exactly-once processing. The source provided no measured notification latency or failure rates, and the 24-hour retry window was not a promise of indefinite retries.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/event-driven-webhooks)
