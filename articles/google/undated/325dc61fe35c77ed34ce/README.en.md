# Detecting Cancer Metastases on Gigapixel Pathology Images

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/9a221d660a543813369a660bea67f0440f28925e8613f908db13ba361e4d9991.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

A technical report proposes a CNN-based framework (Inception V3) that automatically detects and localizes breast cancer metastases in gigapixel H&E-stained lymph node sections, using sliding-window probability heatmaps with the maximum value as the slide-level prediction. The model was trained on Camelyon16 (400 slides, about 270 with pixel-level annotations) with random sampling, rotation/flip, color perturbation, and position jitter augmentation, using 8 GPU replicas and RMSProp. At 8 false positives per slide it detected 92.4% of tumors, exceeding the previous best automated method (82.7%) and a pathologist performing exhaustive search (73.2%); slide-level AUC exceeded 97% on both the Camelyon16 test set and an independent set of 110 slides (NHO-1). A model with only ~3% of the parameters (~300K) achieved similar performance, and ImageNet pretraining, multi-scale input, and color normalization all gave no benefit. The authors also found that two 'normal' training slides (086, 144) were mislabeled and identified 7 incompletely annotated tumor slides.

## Practical use

Useful for understanding deep learning detection design for gigapixel pathology images, including sampling strategies for extreme patch-level imbalance (median 2%), the non-maximum-suppression localization pipeline, and ablation findings on pretraining, multi-scale input, and color normalization—directly relevant to digital pathology algorithm research.

## Evidence and limitations

Results are retrospective algorithm validation on Camelyon16 and 110 NHO-1 slides, with no prospective clinical use or patient outcomes; near-ceiling validation scores limited hyperparameter tuning. Errors concentrated on out-of-focus tissue (macrophages, germinal centers, stroma) and tissue preparation artifacts, and the claim of reduced false negatives in the paper's abstract is a research conclusion, not evidence of clinical efficacy.

[Source](https://arxiv.org/pdf/1703.02442)
