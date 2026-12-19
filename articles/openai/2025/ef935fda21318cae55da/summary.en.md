---
article_id: ef935fda21318cae55da
source_content_hash: 18690ea588acb378437f9bcd535d73969a1dec593ff049ba2a626820e4e6dd3b
source_summary_hash: 9ca26d66dab1fe19c42de31e3a6fa5d526dfb32f155c7d108c08f5be3de1cd03
generated_at: '2026-12-19T06:35:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: outperforming existing solutions in accuracy and reliability—especially
  in challenging scenarios involving accents, noisy environments, and varying speech
  speeds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:15+00:00'
  input_hash: cdbb0fa4a200be2d0e1f12b35e4cdce1c5095f67766045c401672d98a33d9692
---

# Introducing next-generation audio models in the API

OpenAI released new API audio models: speech-to-text models gpt-4o-transcribe and gpt-4o-mini-transcribe, and text-to-speech model gpt-4o-mini-tts. The new speech-to-text models achieve lower word error rates (WER) than Whisper v2 and v3 on several benchmarks, including FLEURS (covering over 100 languages), and are more reliable with accents, noisy environments, and varying speech speeds; gains come from mid-training with reinforcement learning, distillation, and high-quality audio datasets. gpt-4o-mini-tts is the first to support instruction-based control of speaking style (e.g., 'speak like a sympathetic customer service agent'), limited to preset voices.

## Practical use

Developers can use this for model selection: gpt-4o-transcribe for high-accuracy transcription (call centers, meeting notes), mini versions for lower cost, gpt-4o-mini-tts for controllable tone and style in speech output, Agents SDK integration for voice agents, and the Realtime API for low-latency speech-to-speech experiences.

## Evidence and limitations

WER results are OpenAI self-reported benchmark figures, not independently verified; model capabilities, API availability, and pricing may change over time (the blog was updated in August 2025 to note Realtime API general availability). The blog gives no specific WER numbers and indicates custom voices remain a future plan rather than an available feature.

[Source](https://openai.com/index/introducing-our-next-generation-audio-models)
