---
article_id: 48d4ba4c85a14cf42167
source_content_hash: 5bf17f713f290e24c3281fab6236eecb70fb6a980a2c267dc2059aa5e7bd2e94
source_summary_hash: 64700c3d596c3c8c4f83fa01550b5c45ed61ec6eea291873ef8ffe0cd96648dd
generated_at: '2026-11-13T10:52:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This approach achieves comparable sample quality to leading diffusion
  models, while using only two sampling steps.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:55+00:00'
  input_hash: 7d5d7884ecbe78e5d184c0637e72e321bd778a34dff2f3a9c1d62483283d2004
---

# Simplifying, stabilizing, and scaling continuous-time consistency models

The article introduces sCM, which simplifies the theoretical formulation of continuous-time consistency models and stabilizes training, scaling to 1.5 billion parameters on ImageNet 512×512. The authors report that two-step sampling achieves FID within 10% of the teacher diffusion model, with effective sampling compute under 10% of prior best methods. The largest model generates a single sample in 0.11 seconds on one A100, but still relies on initialization and distillation from a pretrained diffusion model.

## Practical use

Provides a reference for low-step image generation, distillation scaling laws, and the trade-off between quality and inference compute.

## Evidence and limitations

Results come mainly from specified image benchmarks and hardware conditions; similar FID does not guarantee equal perceptual quality, and audio and video applications remain future work.

[Source](https://openai.com/index/simplifying-stabilizing-and-scaling-continuous-time-consistency-models)
