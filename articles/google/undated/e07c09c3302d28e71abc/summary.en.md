---
article_id: e07c09c3302d28e71abc
source_content_hash: 56523dfb9a6fc0cefc6ba342b6853c7538c4621815ef48a7fd1c04e454bc3047
source_summary_hash: db34ecb53701f4fbfe68a4aedfdeb4b5447cc63922ddc88312f612825592a00a
generated_at: '2026-11-19T05:33:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Real-time 720p video at up to 24 frames per second, with synchronized
  audio.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:16+00:00'
  input_hash: f624978cf7c303e4f30df219144457ae1545c9eec4d0ebe0c831275bc7d97505
---

# Genie 4 Model Card

The report describes Genie 4, a transformer-based multimodal world generation system built on Gemini Omni Flash, with Gemini handling reasoning and real-time steering. It takes text, images, and live user actions (e.g., keyboard and mouse) as input and outputs real-time 720p video at up to 24 frames per second with synchronized audio, including music, ambient sound, and interactively adjustable dialogue. Trained on video, audio, image, and text data with deduplication, safety, and quality filtering, it was evaluated with human and automated benchmarks against earlier world models such as Genie 3, with reported significant improvements in photorealism, motion smoothness, and real-time steering, and it is planned for distribution via Project Genie.

## Practical use

Readers can learn the system's input/output specifications, architectural dependencies, evaluation dimensions, known limitations, and content-safety mitigations, useful for assessing the application boundaries of real-time interactive world simulation in robot training environments, agent research, or interactive experience development.

## Evidence and limitations

The report calls the model a preview in an early-stage research area: visual details and object permanence drift over long sessions, and complex physical interactions, real-time audio accuracy, text rendering, spatial precision, and long-term consistency remain open problems. Results are developer self-reported comparisons without specific numbers, and frontier safety evaluations are inferred indirectly from Gemini 3.1 Pro and Gemini 3.7 Flash conclusions rather than from direct testing of Genie 4.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Genie-4-Model-Card.pdf)
