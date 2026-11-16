---
article_id: 75637b3f737f439d3f33
source_content_hash: c3eecf7fb46a3f35d0f37f72a30f32e6663d593ed705c962114bc19128f0794c
source_summary_hash: 09555751c038d209e4c0dc2b140dd52299754ff56b1149cda922ba0b4215f810
generated_at: '2026-11-16T15:50:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: for building segmentation we achieve 79.0% mIoU, compared to the high-resolution
  teacher model accuracy of 85.5% mIoU
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 865d09785987b3a25fd322096709394f36fe1f639b2f0e2cc00b80350f1d6511
---

# High-Resolution Building and Road Detection from Sentinel-2

A Google Research technical report describes generating 50 cm resolution building and road segmentation masks from multi-frame 10 m Sentinel-2 imagery using a teacher-student framework. A teacher model trained on 50 cm imagery auto-labels about 10 million training samples, and a student model (HRNet encoder with cross-time feature fusion and mean-fusion decoder) reproduces the teacher's output end-to-end from 32-frame Sentinel-2 stacks. On a manually labeled African validation set, building segmentation reaches 79.0% mIoU (teacher: 85.5%), comparable to a single-frame 4 m model; centroid-based building counting achieves R² 0.912 (MAE 5.67), and building height prediction has 1.5 m MAE using DSM/DTM labels from North America, Europe, and Japan. The report includes ablations on input/output resolution, number of temporal frames, and training set size.

## Practical use

Shows a concrete method and architecture for replacing costly high-resolution satellite imagery with free Sentinel-2 time series for large-scale building and road mapping. The ablation tables directly inform design choices for similar multi-frame super-resolution segmentation projects, and the resulting building data—covering Africa, South/Southeast Asia, and Latin America and publicly available—supports urbanization monitoring and disaster response.

## Evidence and limitations

The student underperforms the teacher (mIoU gap of about 3.3–6.5 points) and struggles with dense small buildings, tree occlusion, deserts, and tall buildings. The method requires a one-time acquisition of substantial high-resolution imagery to train the teacher and 32 cloud-free Sentinel-2 frames, which in cloudy regions (e.g., Equatorial Guinea) can span over two years; results are self-described as preliminary, change detection was not evaluated, and height prediction was evaluated against teacher labels (non-building pixels excluded) rather than human annotations.

[Source](https://arxiv.org/pdf/2310.11622)
