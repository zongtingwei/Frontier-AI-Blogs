# Gemini Live Duplex 1 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/5f77f60cdd0a969df4c20e822e14d1f53eda280765241913680bc7e143076561.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-16

The Gemini Live Duplex 1 model card describes a model bringing real-time full-duplex audio and video conversation to the Gemini family: it continuously processes incoming audio and video streams while speaking, producing low-latency speech with natural overlapping speech, active listening cues, seamless interruption, and real-time visual understanding. It is primarily based on Gemini 3 Pro and extends Gemini 4 Hydrogen, with a 64K-token input context window and 64K-token audio/text output; it was released in December 2026 via Google AI Studio and the Gemini API. Frontier safety evaluations were based on Gemini 3.7 Flash and Gemini 4 Hydrogen results (neither reached any tracked or critical capability level, T/CCL), and since the model adds no meaningful new capabilities or significant performance gains over them, it is judged unlikely to reach any T/CCL; safety work includes ongoing training/development evaluations, specialist human red-team review, and child safety evaluations per Google's AI Principles and generative AI policies.

## Practical use

Helps developers understand the model's full-duplex audio-video capabilities, 64K input/output token limits, known limitations, and frontier safety conclusions before integrating it via AI Studio or the Gemini API, supporting model selection and risk assessment with official documentation.

## Evidence and limitations

The report is primarily based on Gemini 3 Pro, with training data, hardware, software, and acceptable-use details deferred to the Gemini 3 Pro and Gemini 4 Hydrogen model cards; the frontier safety assessment indirectly relies on Gemini 3.7 Flash and Gemini 4 Hydrogen results and did not test this model directly. The model is mainly optimized for English, with potentially variable performance, consistency, and speech quality in other languages; knowledge cutoff is January 2025, hallucinations may occur, jailbreak mitigations are still improving, responses can occasionally be slow or time out, and extended capabilities may consume more tokens.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Live-Duplex-1-Model-Card.pdf)
