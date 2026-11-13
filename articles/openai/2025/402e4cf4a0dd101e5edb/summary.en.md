---
article_id: 402e4cf4a0dd101e5edb
source_content_hash: 82b849673dd1d3b7fccdb0e0704b49c0e441a68828ddb90e8d8830a056b7b71f
source_summary_hash: c1bee507a7bf382962c2ffb615ad2fc2ee8325d3e8349af5fdcc115af3a72dee
generated_at: '2026-11-13T10:49:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The API now supports remote MCP servers, image inputs, and phone calling
  through Session Initiation Protocol
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 51736de16c7d1f5e550294f58d50a0c68d87ba0f020ad45d2c5cd651e26ebe21
---

# Introducing gpt-realtime and Realtime API updates for production voice agents

The article announces the Realtime API's general availability and gpt-realtime, a single model that directly processes and generates audio, adding remote MCP, image input, SIP phone access, and two voices. OpenAI reports the model outperforming the December 2024 version on audio reasoning, instruction following, and function calling benchmarks, alongside async tool calling, reusable prompts, context control, and audio token price cuts for production voice apps.

## Practical use

Serves as a technology selection reference for voice applications like customer support and personal assistants, clarifying how native audio, external tools, phone systems, and image context combine.

## Evidence and limitations

Performance figures come from vendor-reported specific benchmarks, some converted from text questions to audio, and do not directly equal real-world business success rates. Image input means adding pictures to a session, not real-time video streaming; pricing and availability reflect launch-time status only.

[Source](https://openai.com/index/introducing-gpt-realtime)
