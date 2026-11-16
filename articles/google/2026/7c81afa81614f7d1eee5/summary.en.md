---
article_id: 7c81afa81614f7d1eee5
source_content_hash: bb136674b42eaa087423cfdc8625f233ecfd3353f0c803739eebdbb3e790e29d
source_summary_hash: 93f84dca2013f4afb4095badb913f752213ba54fa30f7ca4399b79e8b08a1c17
generated_at: '2026-11-16T12:47:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves an average Word Error Rate (WER) of 4.0% for streaming and
  2.6% for non-streaming use-cases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:50+00:00'
  input_hash: cdad82c011a41d40cf657dc24a38e4be537ccdd82ea0f40f29d0c17bf0d5e10f
---

# Intelligent Transcription with Gemini 3.5 Transcribe

This blog introduces Gemini 3.5 Transcribe, positioned as the company's most precise speech-to-text model, which converts raw audio directly into clean, formatted text. The model handles self-corrections, removes filler words, recognizes custom vocabulary, auto-detects over 85 languages, and provides speaker attribution and word-level timestamps for up to three speakers in pre-recorded audio (3+ speakers is experimental). Citing Artificial Analysis, the blog reports an average Word Error Rate (WER) of 4.0% for streaming and 2.6% for non-streaming; compared to the previous Chirp 3 model, FLEURS benchmark WER is 5.50% streaming and 5.04% non-streaming, with time to final transcription improved by 70%.

## Practical use

Developers can learn about the two APIs (Live API for real-time streaming, Interactions API for pre-recorded audio) and how to integrate the model for voice agents, real-time captioning, and post-call analytics; product integrations include Gboard Rambler, Antigravity, and the Gemini macOS app.

## Evidence and limitations

WER and latency figures come from Artificial Analysis and official self-reported benchmarks, and company testimonials are self-reported; the product is in public preview, and some features (such as Chrome voice input) are not yet available.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe)
