# DeepMind technical report: 3D U-Net for automatic segmentation of head and neck organs at risk in radiotherapy, with a new surface DSC metric

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1d39dd8cc3cc44d54b3a87e36c9fae3945c92aa98de3441d1a71e1e794893cbe.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-01-13

This technical report presents a residual 3D U-Net for auto-contouring 21 organs at risk (OARs) in head and neck radiotherapy planning CTs. The model was trained on 663 de-identified CT scans from UCLH using Adam for 120,000 steps with batch size 32 (32 GPUs), a regularized top-k-percent binary cross-entropy loss, and extensive data augmentation. The report also introduces the surface Dice similarity coefficient (surface DSC), which measures overlap between segmentation surfaces at an organ-specific tolerance τ, set to the 95th percentile of inter-observer variation among three senior oncologists. On a UCLH test set (21 scans with dual independent annotators plus oncologist arbitration as gold standard), the model performed comparably to radiographers with at least 4 years of experience; on an open TCIA test set (28 scans from various US centers), 19 of 21 OARs met pre-set expert-consistency thresholds, with only the right lens and brainstem underperforming, attributed to low image quality in some scans and unclear brainstem boundary definitions. Volume DSC results on the PDDCA test set are also given, alongside a pooled comparison with many published works, and the surface DSC code and annotated TCIA test data were released open source.

## Practical use

Useful for understanding rigorous clinical evaluation design in medical image segmentation: independent dual-expert gold standards, organ-specific tolerances, and a surface DSC metric tailored to contour-correction workload. The open-source surface DSC implementation and labeled data can be directly reused in later segmentation research, and the literature comparison table aids benchmarking of head and neck OAR segmentation methods.

## Evidence and limitations

The report is a retrospective study that did not measure actual clinical time savings or impact on patient outcomes; the authors explicitly note that subsequent clinical studies are needed. It covers only planning CTs (no MRI/PET), excludes some OARs (e.g., optic chiasm, oral cavity) due to insufficient data, the test sets lack protected-feature information so intersectional fairness cannot be analyzed, the ground truth came from a limited number of annotators possibly biased toward one Brouwer Atlas interpretation, and volume DSC comparisons across studies are hard to compare directly due to differing datasets and annotation protocols.

[Source](https://arxiv.org/pdf/1809.04430)
