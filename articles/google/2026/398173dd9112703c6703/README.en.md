# Planetary Geospatial Foundation Models: A New Paradigm for Global Public Health

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d5f791ca6e2aa8ae083cc92a4f7faa396773c176515179d11dbd1df5afae9e81.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-20

This report evaluates whether Population Dynamics Foundation Model (PDFM) embeddings from Google Earth AI improve disease prediction. PDFM uses self-supervised pretraining to encode privacy-preserving aggregated search trends, built environment data (POI density and visit heat), and weather/air quality data into geospatial embeddings (standard version 330-dimensional). Five independent case studies by academic and institutional partners covered four countries (US, Canada, Mexico, DR Congo) and five tasks. Key results: adding cross-border Canadian embeddings to MMR vaccination prediction raised R² from 0.159 to 0.216 (about 36% relative gain) for 146 counties along the US-Canada border; in nowcasting CVD mortality, PDFM performed statistically indistinguishably from ACS covariates requiring multi-year aggregation (GBDT MAE 18.66 vs 19.13) while updating monthly; dengue prediction across ~2,450 Mexican municipalities improved significantly only at a 1-month horizon (mean ΔWIS −0.0051), concentrated in municipalities with active transmission; prospective cholera outbreak prediction across 403 DRC health zones improved significantly at 4- and 8-week horizons (Precision@5 from 0.3435 to 0.3906 and from 0.3556 to 0.4198); in individual-level postpartum depression risk prediction (PRAMS, 332,970 individuals), PDFM gains were minimal (ΔAUC +0.0020), could not replace individual socioeconomic data, and did not narrow any of 21 preregistered demographic gaps.

## Practical use

Demonstrates the feasibility and limits of using geospatial foundation models as off-the-shelf covariates in existing epidemiological workflows: cross-border spatial extrapolation, compensating for multi-year census lag, outbreak-prediction gains at roughly 1–2 month horizons, and limited value of location information for individual-level clinical risk stratification. The Methods section provides full feature definitions and hyperparameters for each task for reproducibility; PDFM embeddings are available to academic and non-commercial researchers on application.

## Evidence and limitations

Evaluation used static embeddings (mainly an October 2023 snapshot), without testing the dynamic advantages of longitudinal monthly updates aligned with prediction periods. DRC has low internet penetration (~19.7% in 2024), requiring search data aggregated over 6 months and PCA-compressed to 200 dimensions; dengue gains were limited to short horizons with slight over-prediction in case-free months; the postpartum depression analysis had temporal mismatch between embeddings (2022–2024 data) and birth cohorts (2012–2021), and global extrapolation scenarios rest on the unvalidated assumption that US score distributions transfer; most applications are population-level and results are retrospective evaluations, not evidence of prospective intervention effects.

[Source](https://arxiv.org/pdf/2610.05699)
