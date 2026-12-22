---
article_id: 962be7f3f9979746fba2
source_content_hash: fe67d3dfcbaf991dbff7eb9adb529f74398d6da57684e9e59cc4b235c185a5e3
source_summary_hash: b680de17def9560082b1c1faa4d7f37a24a4f2362bbab948207a155ed84d0f82
generated_at: '2026-12-22T05:58:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each summary arrives when its thinking block finishes, and response
  text still streams.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:49+00:00'
  input_hash: 2049e610c39ebf4e0de161a4db37069ec0a3ccc302270322c6ecfd5798fae0b4
---

# Thinking summaries no longer stream on Claude Opus 5.6 and Claude Sonnet 5.6

A changelog entry notes that on Claude Opus 5.6 and Claude Sonnet 5.6, thinking summaries are no longer streamed; each summary is returned in one piece when its thinking block finishes, while response text still streams normally. Apps relying on streamed thinking summaries to show progress can switch to streaming token counts (beta). Earlier models are unaffected.

## Practical use

Alerts developers whose apps depend on streaming thinking summaries about the behavior change and points them to streaming token counts (beta) or adjusted progress-display logic.

## Evidence and limitations

It is only a brief official changelog entry with no reason for the change or implementation details; the token count feature is marked beta.

[Source](https://claude.com/changelog/thinking-summaries-no-longer-stream)
