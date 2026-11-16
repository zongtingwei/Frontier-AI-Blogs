# High-Resolution Building and Road Detection from Sentinel-2

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/90ca54c3d11ffd16bc34838ebfb119a289ba6bf9312e1a2dc139828bd42d2ab9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-09-19

A Google Research technical report describes generating 50 cm resolution building and road segmentation masks from multi-frame 10 m Sentinel-2 imagery using a teacher-student framework. A teacher model trained on 50 cm imagery auto-labels about 10 million training samples, and a student model (HRNet encoder with cross-time feature fusion and mean-fusion decoder) reproduces the teacher's output end-to-end from 32-frame Sentinel-2 stacks. On a manually labeled African validation set, building segmentation reaches 79.0% mIoU (teacher: 85.5%), comparable to a single-frame 4 m model; centroid-based building counting achieves R² 0.912 (MAE 5.67), and building height prediction has 1.5 m MAE using DSM/DTM labels from North America, Europe, and Japan. The report includes ablations on input/output resolution, number of temporal frames, and training set size.

## Practical use

Shows a concrete method and architecture for replacing costly high-resolution satellite imagery with free Sentinel-2 time series for large-scale building and road mapping. The ablation tables directly inform design choices for similar multi-frame super-resolution segmentation projects, and the resulting building data—covering Africa, South/Southeast Asia, and Latin America and publicly available—supports urbanization monitoring and disaster response.

## Evidence and limitations

The student underperforms the teacher (mIoU gap of about 3.3–6.5 points) and struggles with dense small buildings, tree occlusion, deserts, and tall buildings. The method requires a one-time acquisition of substantial high-resolution imagery to train the teacher and 32 cloud-free Sentinel-2 frames, which in cloudy regions (e.g., Equatorial Guinea) can span over two years; results are self-described as preliminary, change detection was not evaluated, and height prediction was evaluated against teacher labels (non-building pixels excluded) rather than human annotations.

[Source](https://arxiv.org/pdf/2310.11622)
