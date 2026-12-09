---
article_id: 68bc7af3f1687a6639f1
source_content_hash: ad79e70095df3400ef64ad3a60ad9c442f8acd39224a0008ba7b7298fef3acd3
source_summary_hash: 559f8ece6e83b220b41c73eec201a95d1cc3bcf095d275c0d9e72e188b9781e3
generated_at: '2026-11-16T15:51:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: optimized for high-volume, latency-sensitive tasks like dialogue
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: 3d751a3d16a497152535297d4603627d3090c7c7ef7a7a8cb97621c1b6b02697
---

# Gemini 3.5 Audio (Live Translate, Transcribe, Transcribe Live) Model Card

This model card covers the Gemini 3.5 Audio family—Live Translate, Transcribe, and Transcribe Live—three models built on Gemini 3 Pro and optimized for high-volume, latency-sensitive tasks. Live Translate takes audio and text with a 128K-token context window and outputs audio and text (64K tokens) for real-time low-latency interpretation; Transcribe and Transcribe Live have a 96K-token context window and output text (32K tokens) for real-time context-aware transcription, voice agent features, and low-latency conversational agents. Distribution channels include the Gemini API, Google AI Studio, Google Translate, Vertex AI, Google Search Live, and Google Workspace. Known limitations: Live Translate voices may be inconsistent, change after long pauses, or fixate on one voice in multi-speaker settings; language detection may err on non-native accents, similar languages, or rapid language switching; background noise can introduce artifacts in translated audio; Transcribe models may inherit base-model hallucinations and occasional timeouts. Knowledge cutoff is January 2025. Google states that after internal evaluations and red-teaming, citing frontier safety assessments of Gemini 3.1 Pro and 3.7 Flash, the models do not reach any T/CCL capability level in the Frontier Safety Framework.

## Practical use

Developers can use the card to understand each model's role, input/output specs (context and token limits), distribution channels, and fit for real-time translation, transcription, or low-latency voice agents, and use the documented limitations to anticipate risks in multi-speaker, accented, or noisy settings.

## Evidence and limitations

No numerical benchmark results are given; training data and architecture details defer to the Gemini 3 Pro model card. The frontier safety conclusion relies on assessments of Gemini 3.1 Pro and 3.7 Flash rather than direct evaluation of these three models; known limitations are Google's self-reported statements, with a January 2025 knowledge cutoff.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Audio-Model-Card.pdf)
