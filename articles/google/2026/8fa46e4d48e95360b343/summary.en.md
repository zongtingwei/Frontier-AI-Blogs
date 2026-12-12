---
article_id: 8fa46e4d48e95360b343
source_content_hash: 6f6de33462f4220c7d3edba3cabeb4a33aa63e05d3aeee29869c5b6f2dbd8777
source_summary_hash: c7c8b7066b2195ad2055abc8e134d82160d61dea0480926ca707095a8656de2d
generated_at: '2026-12-11T03:21:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Built for batch transcription on audio up to 8 hours long,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:36+00:00'
  input_hash: 55c4f09cb3fd67a1883e8ab3c0c1c41659749b25cf052aaeb12b95700bcd4e97
---

# Gemini Transcribe 1 & Gemini Transcribe Live 1 Model Card

This model card introduces Gemini Transcribe 1 and Gemini Transcribe Live 1, two speech-to-text (ASR) models both adapted and fine-tuned from Gemini 3 Pro, with architecture, training data, and hardware/software details inherited from the Gemini 3 Pro model card. Gemini Transcribe 1 targets batch transcription with support for audio up to 8 hours, a 1M-token context window, 256K max output, word-level timestamps, and diarization of up to 8 speakers for recordings under 15 minutes; Gemini Transcribe Live 1 targets real-time streaming use cases such as cascaded voice agents and live phone calls (8kHz telephony audio), with a 32K context window, 8K max output, and enhanced recognition of short noisy utterances and alphanumeric strings. Transcribe 1 supports 93 languages and Live 1 supports 88; knowledge cutoff is January 2025. Boundaries include the usual inaccuracy and hallucination risks of foundation models plus occasional latency or timeouts, possible accuracy drops for low-resource dialects and noisy environments, diarization limited to sub-15-minute batch transcription (longer recordings may show truncation, speaker over-segmentation, or timestamp drift), connection duration limits on live streaming sessions, and no concrete benchmark numbers in the report itself (evaluation methods are in the official Evals & Methodology documentation). Frontier safety assessment, inferred from Gemini 3.1 Pro and Gemini 3.7 Flash results, found no meaningful new capabilities or significant performance uplift versus those models and deemed the Transcribe models unlikely to reach any Tracked or Critical Capability Levels (T/CCLs). The report was published in December 2026.

## Practical use

Helps developers and enterprises understand the positioning differences when choosing a speech-to-text solution: Transcribe 1 for long batch transcription (word-level timestamps and diarization), Live 1 for real-time streaming and voice agents, while clarifying practical limits such as the 15-minute diarization cap, language coverage counts, and accuracy risks for low-resource dialects.

## Evidence and limitations

The report provides no concrete benchmark figures, and architecture, training data, hardware/software, and risk details are inherited from the Gemini 3 Pro model card. The frontier safety conclusion is an indirect inference from Gemini 3.1 Pro and Gemini 3.7 Flash rather than direct T/CCL evaluation of the Transcribe models, and all content is official self-reported information published December 2026.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Transcribe-1-Model-Card.pdf)
