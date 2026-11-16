---
article_id: 4262bcfb255e79329966
source_content_hash: 6072bade27a373d79494b128ce430a50fe54ae2b30b40af85d844a8ac1168810
source_summary_hash: 8f1dfbfaf97f0ab2cb2046b7d7188ab7ed0eacc3ab3b8e74009aa9982ccb8e5f
generated_at: '2026-11-16T15:52:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we developed and validated a DL algorithm using CFP from the AREDS
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: c4c18e8261b0b3ebe80a4a382f64a0919aeaf8b2212c42fe6a18af3151146f67
---

# Predicting Progression of Age-related Macular Degeneration from Fundus Images using Deep Learning

A Google AI Healthcare report describes a deep learning algorithm based on Inception-v3 (late fusion of stereo fundus photo pairs, ~22 million parameters, ImageNet pre-trained initialization) trained on the AREDS database (4,628 patients, 9,221 eyes, 71,772 stereo fundus photo pairs) to predict progression to neovascular age-related macular degeneration (nvAMD) within 1 year, evaluated via 10-fold cross-validation against human 4-category and 9-step gradings. In the no/early/intermediate AMD group, the algorithm achieved 78±6% sensitivity at 80% specificity (AUC 0.88±0.02), exceeding the 9-step grading's 67±8% and the 4-category grading's 48±3%; in the intermediate AMD group it reached 57±6% sensitivity (AUC 0.77±0.04) versus 36±8% for the 9-step grading, while the 4-category grading performed at chance level. The actual progression rate in the highest-risk quartile was 12.4% (no/early/intermediate group, 3.7% baseline) and 17.2% (intermediate group, 7.2% baseline), with the lowest quartile below 1%. Appendix two-stage model experiments indicate the algorithm's advantage partly stems from inconsistency in human grading and partly from features not covered by existing grading scales.

## Practical use

Useful for understanding modeling approaches that directly predict short-term nvAMD progression from fundus photos (binary classification rather than replicating grading), including the cross-validation design, sampling strategies to avoid visit-count bias, and ablation analysis of grading-scale granularity; relevant to AMD risk stratification and clinical trial population enrichment study designs.

## Evidence and limitations

This is a retrospective research report not yet validated in real clinical settings. Ground truth relied only on fundus photo grading without fluorescein angiography confirmation of nvAMD; the model's stereo photo input may not fit 2D screening images; the AREDS cohort is predominantly Caucasian with limited ethnic diversity; and sensitivity figures are cross-validation means at an 80% specificity operating point, not clinical diagnostic or efficacy evidence.

[Source](https://arxiv.org/pdf/1904.05478)
