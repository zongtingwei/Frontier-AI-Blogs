---
article_id: 7cd1da82e7d1c3541012
source_content_hash: a22f9ea805b024e0124a62b9114b4ef4aa40738e462c03c4fb3a5e66f44f47f9
source_summary_hash: a4b1dc23cee1f98373c3ddff20d132a77bdcf6bf9f79e6810f965cc8621a8efa
generated_at: '2026-12-16T04:08:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'How Far is Video Generation from World Model:'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:51+00:00'
  input_hash: d75119009f6dd30e3593416429c9cefbf59ab9b5f474e35e2a2158a43be96669
---

# How Far is Video Generation from World Model: A Physical Law Perspective

Researchers from ByteDance Research, Tsinghua University, and Technion systematically tested whether diffusion-based video generation models can learn physical laws from visual data alone. They trained DiT models (22M to 456M parameters) from scratch with a fixed (2+1)D-VAE on 30K to 3M videos (6M for compositional scenarios) in 2D simulators (Box2D and PHYRE) covering uniform motion, elastic collision, projectile motion, and multi-object free-fall collision, measuring error from velocities parsed from generated pixels. In-distribution error approached ground truth (0.012 for DiT-L+3M vs 0.010 GT, down from 0.022 for DiT-S+30K), but out-of-distribution error was roughly an order of magnitude higher (e.g., 0.427 for DiT-L at 3M data) with no improvement from scaling; compositional generalization improved as templates grew from 6 to 60, with human-rated anomaly rates falling from 67% to 10%. Analysis showed case-based generalization—imitating nearest training examples rather than abstract rules—with a matching priority of color > size > speed > shape; appendix experiments found numerical or text conditioning did not help OOD, fine-tuned Stable Video Diffusion also showed much higher OOD error, and the priority order held with a CogVideo VAE.

## Practical use

Provides a reusable quantitative evaluation framework (simulation testbeds, pixel-parsed velocity errors, human anomaly rates) for testing physical consistency in video models. Findings that increasing compositional diversity of training data beats simply scaling data volume, and the color > size > speed > shape attribute priority, can guide dataset design and help diagnose object-consistency failures.

## Evidence and limitations

Conclusions rest on simplified 2D geometric simulations with deterministic classical mechanics, so extrapolation to real-world video with non-rigid objects and textural confounders is uncertain; scale caps (DiT-XL 456M, 6M videos) leave open behavior at larger scale. Compositional generalization relied on subjective human judgment from 10 raters, and the authors themselves note fine-grained physical modeling remains inaccurate when visual representations are ambiguous; the OOD difficulty finding is a setting-specific observation, not a universal verdict on all video models.

[Source](https://arxiv.org/pdf/2411.02385)
