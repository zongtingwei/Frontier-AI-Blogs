---
article_id: 325dc61fe35c77ed34ce
source_content_hash: 2ffc4a6cdea84da717f727eaac7c141b48e3410fab388eacaae5e05dd2d3154d
source_summary_hash: 0f58ee0b57054819c01cf9a76e64f39609410dd4a77c919ec8e3161e82f2255f
generated_at: '2026-11-16T15:52:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: At 8 false positives per image, we detect 92.4% of the tumors
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 814d91b23b02e347d87f5cc7e5bfa0c5417f30b099990f1f5b108afb789e9059
---

# Detecting Cancer Metastases on Gigapixel Pathology Images

A technical report proposes a CNN-based framework (Inception V3) that automatically detects and localizes breast cancer metastases in gigapixel H&E-stained lymph node sections, using sliding-window probability heatmaps with the maximum value as the slide-level prediction. The model was trained on Camelyon16 (400 slides, about 270 with pixel-level annotations) with random sampling, rotation/flip, color perturbation, and position jitter augmentation, using 8 GPU replicas and RMSProp. At 8 false positives per slide it detected 92.4% of tumors, exceeding the previous best automated method (82.7%) and a pathologist performing exhaustive search (73.2%); slide-level AUC exceeded 97% on both the Camelyon16 test set and an independent set of 110 slides (NHO-1). A model with only ~3% of the parameters (~300K) achieved similar performance, and ImageNet pretraining, multi-scale input, and color normalization all gave no benefit. The authors also found that two 'normal' training slides (086, 144) were mislabeled and identified 7 incompletely annotated tumor slides.

## Practical use

Useful for understanding deep learning detection design for gigapixel pathology images, including sampling strategies for extreme patch-level imbalance (median 2%), the non-maximum-suppression localization pipeline, and ablation findings on pretraining, multi-scale input, and color normalization—directly relevant to digital pathology algorithm research.

## Evidence and limitations

Results are retrospective algorithm validation on Camelyon16 and 110 NHO-1 slides, with no prospective clinical use or patient outcomes; near-ceiling validation scores limited hyperparameter tuning. Errors concentrated on out-of-focus tissue (macrophages, germinal centers, stroma) and tissue preparation artifacts, and the claim of reduced false negatives in the paper's abstract is a research conclusion, not evidence of clinical efficacy.

[Source](https://arxiv.org/pdf/1703.02442)
