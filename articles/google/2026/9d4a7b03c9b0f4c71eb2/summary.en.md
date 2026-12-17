---
article_id: 9d4a7b03c9b0f4c71eb2
source_content_hash: c2caaf29615796046f0ff995eb64dfd423f82fc87ab82a27a4f398776ffe6e68
source_summary_hash: dae47abb513f83d7d63ea4ea8df1c26e5f7d6b4df7d20793267c269c2b81955e
generated_at: '2026-12-17T05:51:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: simultaneously processes continuous streams of incoming audio and video
  while
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:52:36+00:00'
  input_hash: 4dd59377f8eff16e6c113d275711dd4599925be316c16db4ee5b159d3dbc87a5
---

# Gemini Live Duplex 1 Model Card

The Gemini Live Duplex 1 model card describes a model bringing real-time full-duplex audio and video conversation to the Gemini family: it continuously processes incoming audio and video streams while speaking, producing low-latency speech with natural overlapping speech, active listening cues, seamless interruption, and real-time visual understanding. It is primarily based on Gemini 3 Pro and extends Gemini 4 Hydrogen, with a 64K-token input context window and 64K-token audio/text output; it was released in December 2026 via Google AI Studio and the Gemini API. Frontier safety evaluations were based on Gemini 3.7 Flash and Gemini 4 Hydrogen results (neither reached any tracked or critical capability level, T/CCL), and since the model adds no meaningful new capabilities or significant performance gains over them, it is judged unlikely to reach any T/CCL; safety work includes ongoing training/development evaluations, specialist human red-team review, and child safety evaluations per Google's AI Principles and generative AI policies.

## Practical use

Helps developers understand the model's full-duplex audio-video capabilities, 64K input/output token limits, known limitations, and frontier safety conclusions before integrating it via AI Studio or the Gemini API, supporting model selection and risk assessment with official documentation.

## Evidence and limitations

The report is primarily based on Gemini 3 Pro, with training data, hardware, software, and acceptable-use details deferred to the Gemini 3 Pro and Gemini 4 Hydrogen model cards; the frontier safety assessment indirectly relies on Gemini 3.7 Flash and Gemini 4 Hydrogen results and did not test this model directly. The model is mainly optimized for English, with potentially variable performance, consistency, and speech quality in other languages; knowledge cutoff is January 2025, hallucinations may occur, jailbreak mitigations are still improving, responses can occasionally be slow or time out, and extended capabilities may consume more tokens.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Live-Duplex-1-Model-Card.pdf)
