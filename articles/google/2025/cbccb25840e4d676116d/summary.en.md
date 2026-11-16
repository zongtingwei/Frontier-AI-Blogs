---
article_id: cbccb25840e4d676116d
source_content_hash: ec434149083994f0e0245283fa514c91a82faff32719e9af9e4f19fd3bd10e5c
source_summary_hash: 6f552abee2087955bb01669f922db1c71fbbfc3386ee49f49c2a67c1a79054e1
generated_at: '2026-11-16T11:06:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our model's 5-day cyclone track prediction is, on average, 140 km closer
  to the true cyclone location
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:10+00:00'
  input_hash: 13cf48c4e6ddf5ba57011b76fb4eb6cbd199e1a11c8ea4651cd65a5f51318ddf
---

# Weather Lab: An Experimental AI Cyclone Prediction Platform with NHC Partnership

The blog introduces Weather Lab, an interactive website from Google DeepMind and Google Research featuring a new experimental cyclone model based on stochastic neural networks that predicts cyclone formation, track, intensity, size and shape, generating 50 possible scenarios up to 15 days ahead. The model is trained jointly on a global reanalysis dataset and a specialized database of nearly 5,000 observed cyclones from the past 45 years; in 2023-2024 tests over the North Atlantic and East Pacific, its 5-day track predictions were on average 140 km closer to true cyclone locations than ECMWF's ENS — comparable to ENS 3.5-day accuracy — and intensity predictions outperformed the average error of NOAA's HAFS regional model. The platform partners with the U.S. National Hurricane Center for scientific validation, and CIRA assessed it as having comparable or greater skill than the best operational models for track and intensity.

## Practical use

Understand the trade-off where global low-resolution models excel at track and regional high-resolution models at intensity, and how a single AI model improves both; the platform offers over two years of historical predictions for download and backtesting, useful for meteorological research and external evaluation.

## Evidence and limitations

Weather Lab is a research tool; live predictions come from models still under development and are not official warnings, which should come from local meteorological agencies; internal evaluations used NHC best-tracks with 2023-2024 test years, and real-time validation during the 2025 hurricane season remains to be confirmed; results are self-reported.

[Source](https://deepmind.google/blog/how-were-supporting-better-tropical-cyclone-prediction-with-ai)
