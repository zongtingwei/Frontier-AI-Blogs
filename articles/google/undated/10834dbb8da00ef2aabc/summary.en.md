---
article_id: 10834dbb8da00ef2aabc
source_content_hash: 1bdf0cb74f490708d2403a17940f7d659cdaca59d02aa71cd5484b6ebf0bf379
source_summary_hash: b24fd0765be029b879d3f98ed461bcf9d73c2c5451f64b363bb173b838c77a3f
generated_at: '2026-12-17T05:51:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the embedding-based approaches improved upon baseline geostatistical
  methods in 13 of 15 (87%) indicators tested
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:52:35+00:00'
  input_hash: a649be9ac3639e04c07c5484a8e68b0d489a6a7e9e4b07aedaf75521e8dc2fbf
---

# Application and Validation of Geospatial Foundation Model Data for the Prediction of Health Facility Programmatic Outputs - A Case Study in Malawi

The study evaluates three geospatial foundation model (GeoFM) embedding sources—Google PDFM, Google AlphaEarth satellite embeddings, and mobile phone call detail records (CDR)—for predicting 15 routine health indicators across 552 health facility catchments in Malawi, using targets from DHIS2 and LIMS (January 2021 to May 2023), XGBoost models, IDW and ordinary kriging baselines, an 80/20 train-test split, and 5-fold cross-validation. Embedding methods outperformed baseline geostatistical approaches on 13 of 15 (87%) indicators, though performance varied by indicator; the Multi-GeoFM model combining all three embeddings was most robust overall, with population density at cross-validation R² 0.63 and test R² 0.64, new HIV cases at test R² 0.68, and child vaccination at test R² 0.55. Baseline methods averaged cross-validation R² of only about 0.09, and for indicators with little underlying data such as tuberculosis and malnutrition, all methods had R² near zero.

## Practical use

Provides empirical reference for supplementing routine health information systems with GeoFM embeddings in low-resource settings: choosing embedding sources (PDFM for count indicators, satellite embeddings for population density and malaria), assessing multi-source embedding integration strategies, and identifying which indicators (e.g., tuberculosis, malnutrition) still depend on improved primary data collection.

## Evidence and limitations

The study is limited to Malawi and may not generalize to other low- and middle-income countries; prediction targets rely on routine DHIS2 and LIMS reporting with variable completeness and accuracy, and excluding facilities with high missingness or zero values may introduce bias. Some indicators (STIs, child vaccination, malnutrition) lacked suitable population denominators for rate calculation; results reflect cross-sectional predictive performance, not causal or efficacy evidence, and conclusions for low-data indicators carry limited reference value.

[Source](https://arxiv.org/pdf/2510.25954)
