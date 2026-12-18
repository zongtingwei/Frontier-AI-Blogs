---
article_id: a193572aa133c67f2d29
source_content_hash: 19d2867c08d242a7434ac4ab13160a09ab3c43191e229201451ae8ef85d0cb5f
source_summary_hash: 8222ab6c6fcb1ec6d57851394cbaee4ff7891e7db27e5bbbc69df7374971ce87
generated_at: '2026-12-18T01:59:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Generation in EBMs spends more compute to continually refine its answers
  and doing so can generate samples competitive with GANs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:42+00:00'
  input_hash: 5a90ae715ee7682c90862d7ea7438b18db3e9e63c5e055047ceab71f1a1f6814
---

# Implicit Generation and Generalization Methods for Energy-Based Models

This OpenAI blog describes progress on stable and scalable training of energy-based models (EBMs). Sampling uses iterative refinement based on Langevin dynamics, and at low temperatures sample quality can compete with GANs while retaining the mode-coverage characteristics of likelihood-based models. Experiments show EBMs can generate images and perform image completion and inter-class morphing, produce stable multi-step robot dynamics trajectories with diverse futures, outperform Flow and autoregressive likelihood models on out-of-distribution classification tests, and conditional EBM classifiers generalize well to adversarial perturbations.

## Practical use

Readers learn EBM sampling mechanisms, the advantages and disadvantages relative to GANs/VAEs/Flows (adaptive compute time, not constrained by a generator network, composable via product of experts), and practical training lessons that can guide choice of generative modeling approaches and research.

## Evidence and limitations

Sample quality comparisons are qualitative without quantitative metrics; adversarial generalization conclusions are limited to the tested datasets. The blog's empirical observations are presented as preliminary evidence whose correctness the authors explicitly state they are uncertain about, and compositional experiments cover only initial synthesis of shape, size, and position.

[Source](https://openai.com/index/energy-based-models)
