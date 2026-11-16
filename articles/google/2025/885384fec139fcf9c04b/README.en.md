# AlphaEarth Foundations: An embedding field model for accurate and efficient global mapping from sparse label data

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2a12ed725ea74157d0da12c5ef86689e713f486189998bb1cfa0cd7121b93c8a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-10

AlphaEarth Foundations (AEF) is an Earth observation embedding field model that fuses Sentinel-1/2, Landsat 8/9, PALSAR-2, GEDI, ERA5-Land, GRACE, GLO-30, NLCD, and Wikipedia/GBIF text into annual embedding fields at ~10 m resolution in 64 bytes. Its architecture combines a Space Time Precision (STP) encoder, temporally conditioned summarization, a von Mises-Fisher bottleneck, batch uniformity and teacher-student consistency, and text contrastive objectives; two versions (~1B and 480M parameters) were trained, with the smaller adopted, using 512 TPU v4s for 56 hours on ~8.4M video sequences and over 3 billion frames. Evaluation across 15 classification, regression, and change-detection tasks on 11 public datasets against CCDC, MOSAIKS, composites, SatCLIP, Prithvi, Clay, and XY/XYZ/ViT baselines showed AEF reduced error by ~23.9% on average under max-trial settings, ~10.4% in 10-shot and ~4.18% in 1-shot; for evapotranspiration (OpenET) regression AEF was the only method with R²>0.2 (R²=0.58±0.01), with emissivity regression R²=0.72. The report also releases global annual embedding field layers (2017–2024, 8-bit quantized), evaluation datasets, and training sample locations.

## Practical use

Gives remote sensing and Earth observation practitioners a ready-to-use low-shot feature space: with only tens to hundreds of labeled samples, kNN or linear probes on the released embeddings can quickly build mapping workflows for land cover, crops, tree species, change detection, and evapotranspiration/emissivity estimation, avoiding custom large-scale labeling and training pipelines. The evaluation protocol and ablation results also serve as a methodological reference for geospatial benchmark design.

## Evidence and limitations

Results come from the report's own 15-task evaluations under max-trial and other low-shot settings, and on some classification tasks AEF's advantage over the runner-up does not exceed ~90% confidence intervals; 10-shot/1-shot variability is very large and the report acknowledges extreme low-shot generalization remains unsolved. The US trees evaluation shows AEF needs far more training observations than SatCLIP; OpenET and ASTER GED are proxy tasks against existing model products rather than direct ground-truth validation; the embedding layers reflect the 2017–2024 release version, and product claims reflect the report as written.

[Source](https://arxiv.org/pdf/2507.22291)
