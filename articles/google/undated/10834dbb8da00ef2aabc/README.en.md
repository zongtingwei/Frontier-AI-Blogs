# Application and Validation of Geospatial Foundation Model Data for the Prediction of Health Facility Programmatic Outputs - A Case Study in Malawi

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ff29f35f2e6339aa8e3403c52c579cd2c5e723e4d3c18d73cef2aee9736cec06.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The study evaluates three geospatial foundation model (GeoFM) embedding sources—Google PDFM, Google AlphaEarth satellite embeddings, and mobile phone call detail records (CDR)—for predicting 15 routine health indicators across 552 health facility catchments in Malawi, using targets from DHIS2 and LIMS (January 2021 to May 2023), XGBoost models, IDW and ordinary kriging baselines, an 80/20 train-test split, and 5-fold cross-validation. Embedding methods outperformed baseline geostatistical approaches on 13 of 15 (87%) indicators, though performance varied by indicator; the Multi-GeoFM model combining all three embeddings was most robust overall, with population density at cross-validation R² 0.63 and test R² 0.64, new HIV cases at test R² 0.68, and child vaccination at test R² 0.55. Baseline methods averaged cross-validation R² of only about 0.09, and for indicators with little underlying data such as tuberculosis and malnutrition, all methods had R² near zero.

## Practical use

Provides empirical reference for supplementing routine health information systems with GeoFM embeddings in low-resource settings: choosing embedding sources (PDFM for count indicators, satellite embeddings for population density and malaria), assessing multi-source embedding integration strategies, and identifying which indicators (e.g., tuberculosis, malnutrition) still depend on improved primary data collection.

## Evidence and limitations

The study is limited to Malawi and may not generalize to other low- and middle-income countries; prediction targets rely on routine DHIS2 and LIMS reporting with variable completeness and accuracy, and excluding facilities with high missingness or zero values may introduce bias. Some indicators (STIs, child vaccination, malnutrition) lacked suitable population denominators for rate calculation; results reflect cross-sectional predictive performance, not causal or efficacy evidence, and conclusions for low-data indicators carry limited reference value.

[Source](https://arxiv.org/pdf/2510.25954)
