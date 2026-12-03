---
article_id: b8d0060e95154b54be1a
source_content_hash: 9923df8de27776140d9980288cf9b972c6debb30c0e080b17679fea944e5fcdb
source_summary_hash: e3f5171b7811638f0361c4ebdba5ffbda3185cdd8a0cda8588a6744960a7d900
generated_at: '2026-12-03T02:38:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: with extended capabilities from Gemini 4 Hydrogen. For more information
  about the model architecture, see the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:38:49+00:00'
  input_hash: 52ff610b7e6ec6c2256f1ea20fcc9d398a1d464646aed7996e36fb8254681993
---

# Gemini 4 Audio (Live, Live Translate) Model Card

This is the model card for Gemini 4 Audio (Live and Live Translate), released December 2026. Gemini 4 Live targets scale and cost efficiency, combining conversational intelligence, fluent dialogue, and visual grounding; Gemini 4 Live Translate provides real-time speech-to-speech translation in over 70 languages. The models are primarily based on Gemini 3 Pro with extended capabilities from Gemini 4 Hydrogen; both support a 128K-token context window and 64K-token output, with Live accepting audio, image, video, and text input and Live Translate accepting audio only. The card gives no specific benchmark numbers, only noting evaluations via automated and human evaluation, expert human review, child safety assessment, and red-teaming, citing Google's AI Principles and Generative AI policy. Frontier safety assessments, based on Gemini 3.7 Flash and Gemini 4 Hydrogen results, conclude Gemini 4 Audio is unlikely to reach any Tracked or Critical Capability Levels (T/CCLs). Known limitations include base-model issues (e.g., hallucination), still-improving jailbreak resistance, occasional latency or timeouts, higher token consumption in extended-capability versions, and a January 2025 knowledge cutoff.

## Practical use

Useful for understanding the positioning of the two variants, input/output specs, distribution channels (Google Antigravity, Gemini API, Gemini App, Google AI Studio, Google Search Live, plus Google Translate and Google Meet for Live Translate), safety evaluation methods, and known limitations, informing use or integration decisions.

## Evidence and limitations

The report omits training data details, hardware/software information, and specific benchmarks and numerical results, which require consulting the Gemini 3 Pro and Gemini 4 Hydrogen documentation and their respective Evals & Methodology documents. The frontier safety conclusion is inferred from evaluations of related models rather than direct testing of this model, and the card may be revised with updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Audio-Model-Card.pdf)
