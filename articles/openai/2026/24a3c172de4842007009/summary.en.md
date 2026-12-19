---
article_id: 24a3c172de4842007009
source_content_hash: 792d707b27af675c2ba2dc21f94ea0dd1daf40263ed4994d31b44170917dece5
source_summary_hash: d82432e2a1c81c5cb300bb77ee49caa8318513a358bc28341e8109816cb5add4
generated_at: '2026-12-19T06:34:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: translates speech from 70+ input languages into 13 output languages
  while keeping pace
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:07+00:00'
  input_hash: 096bf4ae273687bce942f7caa3bf3fa4a9ed5f477b304fd5eab03606816c5df7
---

# Advancing voice intelligence with new models in the API

OpenAI announced three audio models in its API. GPT-Realtime-2 offers GPT-5-level reasoning, parallel tool calls, five reasoning effort levels from minimal to xhigh (default low), and a context window increased from 32K to 128K. GPT-Realtime-Translate translates 70+ input languages into 13 output languages in real time, and GPT-Realtime-Whisper provides low-latency streaming speech-to-text. Benchmarks show GPT-Realtime-2 (high) scores 15.2% higher than GPT-Realtime-1.5 on Big Bench Audio, and (xhigh) 13.8% higher on Audio MultiChallenge. Pricing is $32/$64 per million audio input/output tokens for GPT-Realtime-2, $0.034/min for Translate, and $0.017/min for Whisper.

## Practical use

Developers can use this to pick models for voice assistants, real-time multilingual translation, and live captioning, and to weigh reasoning effort levels, context length, pricing, and safety features (active classifiers, Agents SDK custom guardrails, EU data residency) when planning integration.

## Evidence and limitations

The performance gains come from OpenAI's self-reported audio benchmarks, not independent third-party verification. Use cases from Zillow, Deutsche Telekom, Priceline, and Vimeo are described as in-testing or in-development by partners, with no actual deployment results given, and the Playground demo is time-limited.

[Source](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api)
