---
article_id: aca19848d698d837b3fd
source_content_hash: e0b2788b2cd37fb46af68c9f9edfbe2c9f4bc90fe2d34324c86f3c34ac01f4a9
source_summary_hash: dd6116142390e57d06d89bba1c8093586d6f3298314f9c76b6972a8d58d93479
generated_at: '2026-12-17T05:36:42+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our first full-duplex model that can see, listen, and talk at the same
  time
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:43+00:00'
  input_hash: 33e68aa5700b4bc265482039d6473dae5602c1bd6337b3d42c023a1fe7aea8f6
---

# Gemini Live 1 and Gemini Live Duplex 1 Real-Time Audio-Visual Conversation Models

The blog introduces two models based on Gemini 4 Live: Live 1 targets production voice agents across more than 70 languages and 2,000 voices, while the primarily English-optimized Duplex 1 can see, listen, and speak simultaneously, with listening cues and bidirectional interruption. Google reports an 88.4% Full-Duplex-Bench v1.5 average for Duplex 1 and an increase in Live 1's Tau-Bench 3.0 Voice task completion from 79.2% to 88.0%; it also introduces LiveAV-Bench for joint real-time audio-visual evaluation, while both models offer a 95% discount on cached input tokens and SynthID audio watermarks.

## Practical use

Developers could then use Google AI Studio, the Live Interactions API, and related integrations to build real-time collaborators or production voice agents. Live 1 was also rolling out to Gemini Live on mobile, supporting multilingual task execution and continuous audio-visual interaction.

## Evidence and limitations

Rankings and scores come from company-cited leaderboards and evaluations and do not establish performance in every real-world setting. Duplex 1 is primarily optimized for English, LiveAV-Bench is newly introduced, and continuous streams raise safety issues such as inadvertently affirming harmful content and real-time monitoring, warranting review of the model cards.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1)
