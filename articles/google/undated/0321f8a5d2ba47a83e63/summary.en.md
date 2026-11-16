---
article_id: 0321f8a5d2ba47a83e63
source_content_hash: ad7dc750d6c652c7142de6958b339d3c4f29197a19d997488dd22124a35a2b3d
source_summary_hash: f47647778a1754f323ac00df40c738574dbb54273a690262e0d3b1a677e8d7c8
generated_at: '2026-11-16T15:52:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: decomposing 3D images with various numbers of objects in a single forward
  pass
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 566643d3d940fe2a7f17ab7ab45d19df54149e910830ff3d1b3d5fef5eb00142
---

# Attend, Infer, Repeat: Fast Scene Understanding with Generative Models

The AIR framework uses recurrent neural networks to perform amortized variational inference over structured image models: at each step it attends to and explains one object, outputting presence (zpres), appearance/category (zwhat), and position (zwhere) variables, deciding itself how many inference steps to take. Continuous variables are trained with the reparameterization trick and discrete variables with likelihood-ratio estimators plus neural baselines. Experiments show unsupervised counting, localization, and classification of digits on multi-MNIST (0–2 digits per image, 50×50), stroke-like decomposition on Omniglot, parsing of overlapping sprites, and the DAIR variant (using a partial-reconstruction-error canvas) outperforming AIR and DRAW on digit count extrapolation (0,1,2→3) and interpolation (0,1,3→2), with DRAW sometimes learning to ignore a digit. In 3D experiments using a fully specified MuJoCo renderer (finite-difference gradients), AIR unsupervisedly infers object count, category, and pose, beating a fully supervised baseline on reconstruction and counting in tabletop scenes with repeated tableware. Inference is fast: ~5.6 ms per image on MNIST (GPU) and ~8 ms per 3D scene (CPU), faster than real time.

## Practical use

A classic reference for unsupervised multi-object decomposition and variable-length latent variational inference, with full AIR/DAIR model structure, gradient estimation methods, 3D renderer inference details (Section I), and speed data (Section J), useful for reproducing or designing amortized inference or 'vision as inverse graphics' systems.

## Evidence and limitations

Experiments are limited to synthetic settings (multi-digit MNIST, Omniglot, sprites, tabletop tableware) with caps on object counts (e.g., N=3; max 2 digits on MNIST); transfer to real scenes relies on color and scale perturbations, and the report acknowledges robust transfer remains hard. Rotation angles are hard to estimate accurately in 3D due to downsampling and blur, and the model assumes scenes decompose into objects, with reconstruction loss usage and natural image diversity noted as open challenges.

[Source](https://arxiv.org/pdf/1603.08575)
