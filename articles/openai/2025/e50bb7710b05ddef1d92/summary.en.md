---
article_id: e50bb7710b05ddef1d92
source_content_hash: 9e6f7ec7f925f041cae1371f5a35937facded123eea725a6c1e7b61a2b4c99be
source_summary_hash: cf7c331233a188fcf8954c3187f6dd1c6c54b91e112a0a90c0ca8a2d25ede1df
generated_at: '2026-12-18T01:58:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the platform orchestrates nine specialized large language models and
  more than 80 integrated tools
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:26+00:00'
  input_hash: c16c42a2c69dcc5d586a67199157afa953629d928e8d6d3c97dc394d4766b621
---

# Genspark ships no-code personal agents with GPT-4.1 and OpenAI Realtime API

In April 2025, Genspark pivoted from AI search to launch Super Agent, a no-code autonomous agent that can make phone calls, create slideshows, and generate videos. The system orchestrates nine large language models and over 80 integrated tools: GPT-4.1 handles research and structured output (1M token context window, strict JSON output, automatic prompt caching), and GPT-image-1 handles image generation. Its Call For Me feature makes real-time calls via the OpenAI Realtime API with speech-to-speech capabilities, while a shadow model monitors and guides the conversation through a message queue. Officially reported figures include $36M ARR within 45 days, eight major agent features shipped in 70 days, a 20-person team, and no paid advertising.

## Practical use

A useful technical-architecture case study for building no-code agent products on OpenAI's multimodal APIs, covering multi-model orchestration, a two-layer call system design on the Realtime API, and using prompt caching to cut latency and cost in multi-step workflows.

## Evidence and limitations

The growth figures (ARR, shipping speed) are company-reported or relayed from an OpenAI blog, without independent audit. Feature descriptions reflect the state at blog publication and may not reflect current availability; the case is a single example and does not guarantee replicability for similar products.

[Source](https://openai.com/index/genspark)
