---
article_id: 958e4de77f0fe2fd08b6
source_content_hash: 63529afce5de6f7fc0068566110ec1e7df0e7794685dd7a2a968054d03e22500
source_summary_hash: e468ea0ceb58fe0166136bae252b29b83cc8ad265739f2a2be059c5aa1f98b2b
generated_at: '2026-11-16T11:06:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: delivering consistent energy savings of around 30 percent on average
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:20+00:00'
  input_hash: ccfc32d422060a60d273d3c4d18149465275815790cf8dab5a11f0f801d1a201
---

# Safety-first AI for autonomous data centre cooling and industrial control

This blog describes how DeepMind and Google upgraded their earlier AI cooling recommendation system to direct control: every five minutes, cloud-based AI pulls sensor snapshots, uses deep neural networks to predict how candidate actions affect future energy consumption, and selects energy-minimizing actions under safety constraints, verified by the local control system before implementation. According to the official report, the system delivered consistent average energy savings of around 30 percent after a few months, improving from 12 to about 30 percent over nine months.

## Practical use

Documents the safety design of an industrial AI control system, including uncertainty estimation, two-layer verification, and the ability to exit AI control mode at any time—useful as a reference case for similar control applications.

## Evidence and limitations

Energy savings figures are Google's official reports at the time; the system's optimization boundaries were deliberately narrowed for safety. Results cover data centre cooling only, with no validation in other industrial settings reported.

[Source](https://deepmind.google/blog/safety-first-ai-for-autonomous-data-centre-cooling-and-industrial-control)
