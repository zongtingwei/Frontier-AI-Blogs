# Gemini 3.5 Audio (Live Translate, Transcribe, Transcribe Live) Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/5e53491613a6f3b78d1f308b02b63526ccea79fc74bc5334eb1fbd34dd348085.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 26 August 2026

This model card covers the Gemini 3.5 Audio family—Live Translate, Transcribe, and Transcribe Live—three models built on Gemini 3 Pro and optimized for high-volume, latency-sensitive tasks. Live Translate takes audio and text with a 128K-token context window and outputs audio and text (64K tokens) for real-time low-latency interpretation; Transcribe and Transcribe Live have a 96K-token context window and output text (32K tokens) for real-time context-aware transcription, voice agent features, and low-latency conversational agents. Distribution channels include the Gemini API, Google AI Studio, Google Translate, Vertex AI, Google Search Live, and Google Workspace. Known limitations: Live Translate voices may be inconsistent, change after long pauses, or fixate on one voice in multi-speaker settings; language detection may err on non-native accents, similar languages, or rapid language switching; background noise can introduce artifacts in translated audio; Transcribe models may inherit base-model hallucinations and occasional timeouts. Knowledge cutoff is January 2025. Google states that after internal evaluations and red-teaming, citing frontier safety assessments of Gemini 3.1 Pro and 3.7 Flash, the models do not reach any T/CCL capability level in the Frontier Safety Framework.

## Practical use

Developers can use the card to understand each model's role, input/output specs (context and token limits), distribution channels, and fit for real-time translation, transcription, or low-latency voice agents, and use the documented limitations to anticipate risks in multi-speaker, accented, or noisy settings.

## Evidence and limitations

No numerical benchmark results are given; training data and architecture details defer to the Gemini 3 Pro model card. The frontier safety conclusion relies on assessments of Gemini 3.1 Pro and 3.7 Flash rather than direct evaluation of these three models; known limitations are Google's self-reported statements, with a January 2025 knowledge cutoff.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Audio-Model-Card.pdf)
