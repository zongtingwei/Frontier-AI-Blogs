---
article_id: 376e7b22a833b6480875
source_content_hash: ff2da728211c7e695e98da44851802e4ff21dd6d5a38bc854ee5775f67447226
source_summary_hash: 8a9a877ef788ed4817728c7a35534fc2bd62e497a9600e68ef6cf6c213337852
generated_at: '2026-11-16T15:52:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Gemini 3.1 Flash Live: Audio, images, video, and text with a token
  context'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 4efda3485ab6dbfa81d496d175fd7c38db03fbdd6d1dc25cde878bc6f99b679e
---

# Gemini 3.1 Flash Audio (Flash Live, TTS) Model Card

The report introduces Gemini 3.1 Flash Audio, the native audio output capability of Gemini 3.1 Flash, offered in two forms: Flash Live and Flash TTS, based on Gemini 3 Pro. Flash Live accepts audio, images, video, and text with up to 128K token context and outputs audio and text capped at 64K tokens, for low-latency real-time speech and video interaction; Flash TTS accepts up to 16K tokens of text and outputs up to 32K tokens of audio, with official claims of improved controllability, expressiveness, and audio quality. Distribution channels include the Gemini App, Google AI Studio, Gemini API, NotebookLM, and Vertex AI. On safety, the report describes ongoing training and development evaluations, expert human red-team reviews, and pre-launch ethics and safety reviews aligned with Google's safety policies to prevent harmful content; frontier safety assessment cites the conclusion that Gemini 3.1 Pro with Deep Think did not reach the Frontier Safety Framework's Critical Capability Levels (CCLs), from which the company infers the less capable Flash Audio is also unlikely to reach CCLs. Known limitations, acceptable use, and risk mitigations all point to the Gemini 3 Pro model card.

## Practical use

Helps developers quickly understand Flash Live and Flash TTS input/output specifications (128K/64K and 16K/32K tokens), distribution channels, and intended use cases, as well as Google's safety evaluation framework and how its frontier safety conclusion is inferred, aiding model selection and compliance review.

## Evidence and limitations

The model card provides no training data, hardware, software details, or specific benchmark scores, deferring to the Gemini 3 Pro model card and external evaluation methodology pages; the frontier safety conclusion is indirectly inferred from Gemini 3.1 Pro evaluations rather than a direct assessment of this model. Audio quality and expressiveness claims are self-reported without independent verification data; the report was published in March 2026 and updated in April 2026.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Audio-Model-Card.pdf)
