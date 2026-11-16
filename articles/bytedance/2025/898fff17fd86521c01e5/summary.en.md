---
article_id: 898fff17fd86521c01e5
source_content_hash: bf315d2c023a612db7c1bcedc77fb9142757bd94b06597d3395deec26e28f145
source_summary_hash: f797d337eccc2e2db7de922e5ba72daf33c1c4b61b55ced7b0d17dfb126ce16a
generated_at: '2026-11-16T08:49:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: collected over 800 data points in Chinese across 270 topic groups
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:49:14+00:00'
  input_hash: 8ef7002bfd3fd9ff3eaed01a8eede1e6cd0277649ff1f1b40d4d79c1c86577d8
---

# Doubao Realtime Voice Model Is Available Upon Release! High EQ and IQ

The Doubao Realtime Voice Model was released on January 20, 2025 and rolled out in the Doubao app version 7.2.0. It is an end-to-end system combining speech understanding and generation, replacing the ASR-LLM-TTS cascade approach, and supports voice control, role-play, singing, and low-latency interruptible conversations. In ByteDance's internal testing, dozens of testers provided over 800 data points in Chinese, yielding an overall satisfaction score of 4.36/5, higher than GPT-4o's 3.18.

## Practical use

Readers learn about the era's end-to-end voice conversation approach (joint speech-text modeling, interleaved multimodal pretraining, and RL post-training), how it differs functionally from cascade pipelines, and the design of the official satisfaction evaluation covering human-likeness, helpfulness, EQ, stability, and fluency.

## Evidence and limitations

The evaluation is a ByteDance self-reported result based on only 27 Chinese testers aged 21-33, with no third-party verification. The model mainly supports Chinese, offers no multilingual support beyond English conversations, has limited dialect and accent coverage, requires ongoing safety work, and its current capabilities should be checked against official updates.

[Source](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq)
