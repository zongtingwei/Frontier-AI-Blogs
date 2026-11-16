---
article_id: d5041e926ba1d4674e09
source_content_hash: c71330b1473889b992e74ca366c3ccba83607ccabbce557521b7e39337776030
source_summary_hash: 721503694558a33c5b45320d4d89fe8166694b027df00a93f24640c65cecc3ca
generated_at: '2026-11-16T15:50:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a significant gap in performance (91.4% vs 43.6%), suggesting that
  there is significant room
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 6e1cf86f736d764684878952ec69e7e12d0abd8cd9abc41c28865e59a272a2ff
---

# Perception Test: A Diagnostic Benchmark for Multimodal Video Models

DeepMind's report introduces the Perception Test benchmark, using 11.6k real videos (averaging 23 seconds) filmed by about 100 participants following 37 scripts to evaluate how pretrained multimodal models transfer across four skill areas (Memory, Abstraction, Physics, Semantics) and four reasoning types (descriptive, explanatory, predictive, counterfactual). The videos carry six types of dense annotations: roughly 190k object tracks, 8.6k point tracks, 73.5k action segments, 137k sound segments, 38k multiple-choice video QA (mc-vQA), and about 6k grounded video QA (g-vQA), split approximately 20%/50%/30% into finetuning, validation, and held-out test sets (accessed via an evaluation server), with six defined tasks: object tracking (average IoU), point tracking (average Jaccard), temporal action/sound localization (mAP), mc-vQA (top-1), and g-vQA (HOTA). Baseline results show a human baseline of 91.4% on mc-vQA versus only 43.6% zero-shot and 45.8% 8-shot for Flamingo-3B, with below-random performance on counterfactual questions; SiamFC degrades notably on object tracking with moving cameras and moving objects; and the MDETR+Stark g-vQA baseline reaches only 0.1 HOTA.

## Practical use

Useful for systematically diagnosing weaknesses of multimodal video models in memory, intuitive physics, abstraction, and semantic understanding; the per-task baseline numbers serve as comparison references, and the finetune/validation split and evaluation code are open-sourced, making it a good reference for model evaluation and future task design.

## Evidence and limitations

The report presents 2023-era baselines covering only the models and limited scripted scenarios of that time; the Flamingo baselines did not use the audio modality, and some baselines are ad hoc combinations (e.g., MDETR+Stark). The human baseline is based on a 126-question subsample, and the videos mostly depict tabletop object manipulation, so they do not represent all real-world scenarios.

[Source](https://storage.googleapis.com/dm-perception-test/perception_test_report.pdf)
