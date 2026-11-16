# Predicting Progression of Age-related Macular Degeneration from Fundus Images using Deep Learning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/03182cfa4e2887811983bae8c1af79dc75fc99922b2a5e5a4c78d0ae07f50d8f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

A Google AI Healthcare report describes a deep learning algorithm based on Inception-v3 (late fusion of stereo fundus photo pairs, ~22 million parameters, ImageNet pre-trained initialization) trained on the AREDS database (4,628 patients, 9,221 eyes, 71,772 stereo fundus photo pairs) to predict progression to neovascular age-related macular degeneration (nvAMD) within 1 year, evaluated via 10-fold cross-validation against human 4-category and 9-step gradings. In the no/early/intermediate AMD group, the algorithm achieved 78±6% sensitivity at 80% specificity (AUC 0.88±0.02), exceeding the 9-step grading's 67±8% and the 4-category grading's 48±3%; in the intermediate AMD group it reached 57±6% sensitivity (AUC 0.77±0.04) versus 36±8% for the 9-step grading, while the 4-category grading performed at chance level. The actual progression rate in the highest-risk quartile was 12.4% (no/early/intermediate group, 3.7% baseline) and 17.2% (intermediate group, 7.2% baseline), with the lowest quartile below 1%. Appendix two-stage model experiments indicate the algorithm's advantage partly stems from inconsistency in human grading and partly from features not covered by existing grading scales.

## Practical use

Useful for understanding modeling approaches that directly predict short-term nvAMD progression from fundus photos (binary classification rather than replicating grading), including the cross-validation design, sampling strategies to avoid visit-count bias, and ablation analysis of grading-scale granularity; relevant to AMD risk stratification and clinical trial population enrichment study designs.

## Evidence and limitations

This is a retrospective research report not yet validated in real clinical settings. Ground truth relied only on fundus photo grading without fluorescein angiography confirmation of nvAMD; the model's stereo photo input may not fit 2D screening images; the AREDS cohort is predominantly Caucasian with limited ethnic diversity; and sensitivity figures are cross-validation means at an 80% specificity operating point, not clinical diagnostic or efficacy evidence.

[Source](https://arxiv.org/pdf/1904.05478)
