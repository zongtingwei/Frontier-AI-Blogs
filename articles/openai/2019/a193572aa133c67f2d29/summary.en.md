---
article_id: a193572aa133c67f2d29
source_content_hash: 402338779a5cb0ddc1de84f37908a4f89072ae8d918b1ac97808da10c5890033
source_summary_hash: 89bb49b059b186a2b7a729cd3c127de8af47f208bc72abae5c3681ffe31880a7
generated_at: '2026-11-13T10:53:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: To generate samples from EBMs, we use an iterative refinement process
  based on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:58+00:00'
  input_hash: 64b32a9ae31820141e0b7762924d1596f90fdabfa9092529b982813d0bfab54b
---

# Implicit generation and generalization methods for energy-based models

The article describes training energy-based models via Langevin dynamics to iteratively optimize the energy of samples, without an explicit generator network, with sample quality improving as more computation is spent at generation time. The authors report experiments on image generation, inpainting, class transformation, and robot dynamics trajectory generation, plus advantages on out-of-distribution data and adversarial perturbation evaluations. Composing two energy models to generate shape-size-position combinations never seen together is presented as preliminary evidence of compositional ability.

## Practical use

Offers a methodological reference for generation-time compute budgets, composing energy functions, and modeling multiple possible futures.

## Evidence and limitations

The arguments for sampling from the true distribution rely on an infinite-time limit, so finite-step sampling does not directly inherit those guarantees. The compositional evidence is preliminary, and the robot work is trajectory generation only, with no physical deployment validation reported.

[Source](https://openai.com/index/energy-based-models)
