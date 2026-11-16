---
article_id: fc4024ef802c95f7a429
source_content_hash: c6779430e6e8e6cecafb9303ce6c85ea4361dea11f3ebb362e96bb84f95c7e36
source_summary_hash: b397134ae811909e7ee70c2209e4ab1215ad3c132a72a795b1335397bc5d4aa6
generated_at: '2026-11-16T15:58:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: covering flood-prone regions around rivers with a total area of 287,000
  km2
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:58:11+00:00'
  input_hash: b7a247cfb75cf2c5bc06337045101cbc76217c842f8e053be25dfef2d0e553a4
---

# Flood forecasting with machine learning models in an operational framework

This technical report describes Google's end-to-end real-time flood warning system for large rivers with gauging stations, comprising four subsystems: data validation, water level forecasting, inundation modeling, and alert dissemination. Water level forecasting uses linear regression and LSTM networks (a dual hindcast/forecast LSTM with weights shared across stations, using a CMAL distribution for uncertainty), while inundation modeling uses a Thresholding model (inundation extent only) and a newly proposed Manifold model that computes extent and depth from a DEM, benchmarked against a hydraulic model based on the St. Venant equations. During the 2021 monsoon season, the system covered 376 target gauging stations and 287,000 km2 of flood-prone area in India and Bangladesh, with water level forecasting applied at 167 stations and inundation models at 233 stations, mapped at 16x16 m2 resolution. Evaluation showed LSTM clearly outperforming linear regression (median Persistent-NSE 0.67 vs 0.60); Thresholding outperformed the hydraulic model (average F1 75.08% vs 70.47% across 11 AOIs) at lower computational and manual cost; and Thresholding and Manifold achieved median F1 of roughly 69% and 76% under cross-validation and leave-extreme-out testing. About 115 million notifications were sent, reaching roughly 22 million people, via Google Search, push notifications, and maps in nine local languages.

## Practical use

Offers a rare public case study of an operational flood warning system, detailing the practical architecture (state-passing dual LSTM, pixel-level threshold learning, Laplace-interpolated water surfaces), training data scale and metrics (NSE, Persistent-NSE, F1, leave-extreme-out validation), and quantified accuracy and deployment-cost comparisons of ML models against physical hydraulic models—a useful benchmark for similar operational systems.

## Evidence and limitations

The system targets only large gauged rivers, relying on 6–7 years of historical water level data and upstream stations, and does not apply to ungauged basins, small-to-medium basins (<1,000 km2), or flash floods. Ground truth for inundation depth is lacking, so the Manifold model was trained and validated only on extent and its depth accuracy is not tested at scale; the reported metrics are historical results for specific basins in India and Bangladesh and are not fully comparable to other systems (e.g., the US NWS) evaluated on different basins, and the code is proprietary with water level data being government property that cannot be redistributed.

[Source](https://arxiv.org/pdf/2111.02780)
