---
article_id: b8a75fb67d8179220690
source_content_hash: 3e5b0f66eda59a5905460db315b285d277ab29fb6f0f42087a0883fa827b16df
source_summary_hash: eaa8251d65f36a6a29258ef94e478a2c625b094a46d3bd1eedebedc2915e73f2
generated_at: '2026-11-13T10:46:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑Live‑1 handles listening and speaking in a single model, simplifying
  the voice layer.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: b5b3605484f91d8525d118a7369f003e149d747e9b11c343b4d5344e8df9bf0c
---

# Build more natural voice experiences with GPT-Live-1 in the API

OpenAI introduced the GPT-Live-1 API for developers, handling listening and speaking in a single model that manages interruptions, pauses and background noise, while delegating deep reasoning and tool calls to backend models. Developers can adjust tone, pace and style, and combine transcription, turn detection and phone support into voice workflows. OpenAI reports a Full Duplex Bench score 30 percentage points higher than GPT-Realtime-2.1, and Speak's early evaluation reported nearly 80% fewer learner interruptions.

## Practical use

Helps voice product teams understand the division between front-end conversation and back-end reasoning, and design evaluations around interruption handling, latency, task completion rates and cost.

## Evidence and limitations

Benchmark results come from the company's own evaluations, with some scores dependent on specified backend models and inference settings; Speak's result is an early evaluation in a specific tutoring scenario. The $0.05 per minute figure refers only to the front-end voice layer price at the time.

[Source](https://openai.com/index/introducing-gpt-live-1-in-the-api)
