---
article_id: 5f63fad6677a74c4742e
source_content_hash: 2a22b892d14c4118ff31c38a8880ed9be446ef5c6676a738bc3de912029531cf
source_summary_hash: a786158e7f1f80a7678c7cea6fb4be996707145f789af82b8a845f80fd33ea83
generated_at: '2026-11-16T15:51:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a stream of over 100 visual classification tasks, sorted chronologically
  and extracted from papers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 3a3e0e0d1d7c40e6b97a079f4cbeff2f603719a8191a4f51515ffca170a34673
---

# Nevis'22: A Stream of 100 Tasks Sampled from 30 Years of Computer Vision Research

DeepMind's Nevis'22 (Never-Ending VIsual-classification Stream) benchmark contains 106 chronologically ordered image classification tasks (~8 million images) extracted from papers at major CV conferences (BMVC, ECCV, CVPR, ICCV) from 1992–2021, keeping only tasks with public, non-deprecated, permissively licensed datasets, deduplicated within 10-year windows, and spanning OCR, objects, textures, scenes, faces, satellite, medical, and other domains. The stream is split into a 79-task meta-train stream (first 27 years) and a 27-task meta-test stream (last 3 years) with no access to future tasks; performance is measured via the Pareto frontier of meta-test average error versus cumulative FLOPs over the full stream, with hyperparameter search costs counted. Among baselines, all transfer methods beat independent training, with dynamic task-relevance-based sequential fine-tuning (FT-d) best (about 5% absolute error advantage over the worst method); extending pretrained models (ImageNet supervised, plus CLIP trained on ALIGN/LTIP) with in-stream fine-tuning (PT-ext + FT-d) lowers error further; multi-task learning is computationally unattractive due to representation re-learning, and Bayesian hyperparameter optimization did not improve the Pareto frontier. Ablations show all methods transfer poorly to OCR and late-arriving medical/COVID X-ray domains, cannot aggregate small datasets to benefit large tasks, and removing ImageNet raises FT-d meta-test error by 3%.

## Practical use

Useful for learning large-scale evaluation design at the intersection of continual learning, meta-learning, and AutoML: it provides a reproducible stream-construction pipeline, training/evaluation protocol (Algorithm 1), open-source code (github.com/deepmind/dm_nevis), a 24-task short stream and lower-budget configs for compute-constrained users, plus detailed ablations (fine-tuning chains, transfer matrices, task orderings, ensembles).

## Evidence and limitations

Results come from the report's own baseline implementations, with images resized to 64×64, which is clearly suboptimal for detail-sensitive tasks such as crowd counting; only supervised classification is covered, not multimodal or RL settings. Baselines exclude specialized continual learning methods, some conclusions (e.g., FT-d beating MT) depend on specific compute budgets and seeds, and reported error and FLOPs figures reflect only the 2022 experimental conditions.

[Source](https://arxiv.org/pdf/2211.11747)
