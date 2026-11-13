---
article_id: 24a3c172de4842007009
source_content_hash: c67a9bcf4e5107a92ef4ea8c5b724bb0ae1d6f26ea0b68f55da95b55ddb44d59
source_summary_hash: 350c207e6e987983790c28083db2172b26a6bd6813c2b168da557360acc65529
generated_at: '2026-11-13T10:45:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The model can call multiple tools at once and make those actions audible
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: d83fc13ccb10b8941f12114c84cc9bcb413113ccb71682a26840fcc661952526
---

# Advancing voice intelligence with new models in the API

The article introduces three audio models then available in the Realtime API: GPT-Realtime-2 for real-time reasoning and tool calling, GPT-Realtime-Translate supporting translation from 70+ input languages into 13 output languages, and GPT-Realtime-Whisper for streaming transcription. Realtime-2 adds parallel tool calling, adjustable reasoning effort, and longer context to support task execution during continuous conversations. OpenAI also reports audio benchmark improvements and describes applications including real-time translation, captions, meeting notes, and safety guardrails.

## Practical use

Helps developers distinguish model roles across voice task execution, real-time translation, and streaming transcription, and weigh trade-offs among reasoning effort, response latency, tool feedback, and cost.

## Evidence and limitations

Benchmark gains correspond to specific benchmarks and reasoning settings and may not hold across all languages or production scenarios. Customer examples include tests and future plans, and the article lacks comprehensive latency or transcription error rate data.

[Source](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api)
