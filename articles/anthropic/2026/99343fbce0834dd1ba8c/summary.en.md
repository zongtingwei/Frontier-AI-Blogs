---
article_id: 99343fbce0834dd1ba8c
source_content_hash: 2c59f9aad4328c812d713b6a0be27fe28ccc5cbf7837b14dfed73ffd84e4c009
source_summary_hash: 5a6da3107b52083257872f3ced18026dd69b18424f126cdbbded6a6b6a7adec6
generated_at: '2026-12-04T12:17:20+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: all requests to them on the Claude API return an error
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:20+00:00'
  input_hash: 9f1b16d82d782c5b81db0a959c0ea7e8501c3bb243ca373e1e43885ec6e3d3a1
---

# Claude Sonnet 4 and Opus 4 Retired

The changelog states that Claude Sonnet 4 (`claude-sonnet-4-20250514`) and Claude Opus 4 (`claude-opus-4-20250514`) had been retired, with all requests to them on the Claude API returning an error, so applications still calling them needed a different model ID. Anthropic recommended Claude Sonnet 4.6 and Claude Opus 4.8, while researchers could request continued access through the External Researcher Access Program.

## Practical use

This identifies the model IDs developers must replace and the access-request route available to researchers.

## Evidence and limitations

The changelog does not specify the error format, migration compatibility, or performance differences between replacements; continued research access requires an application.

[Source](https://claude.com/changelog/sonnet-4-and-opus-4-retired)
