---
article_id: c5ed64e39d0c81b756c4
source_content_hash: 90dc2e3b3d572b5adb7b01c25530a1a96f5e8a96d73e4576268f05ef5c8c87db
source_summary_hash: 07d770cdc64ba038100363666f5047f15c53fa835baf90d3b28b9c477ddd4edf
generated_at: '2026-11-13T10:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The Realtime API improves this by streaming audio inputs and outputs
  directly, enabling more natural conversational experiences.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: d12ffec562098991bd2b8eacf6f2813e1107342b4ec0fb0095be6a3d49458a2c
---

# Introducing the Realtime API

The article introduces the Realtime API public beta, which streams audio over a persistent WebSocket connection with GPT-4o, supporting voice conversations, automatic handling of interruptions, and function calling, reducing the chained pipeline of transcription, text reasoning, and speech synthesis. It also describes the Chat Completions audio interface for lower realtime needs; later notes record added voices, cached pricing, removal of simultaneous session limits, and general availability in August 2025.

## Practical use

Helps developers compare architectural tradeoffs between realtime voice streaming and standard audio requests, and understand how to connect conversations to business actions and customer information.

## Evidence and limitations

Initial model, pricing, and limits are historical launch conditions partly superseded by later notes; partner applications provide no educational or health outcome validation, and safety test conclusions do not eliminate all misuse risks.

[Source](https://openai.com/index/introducing-the-realtime-api)
