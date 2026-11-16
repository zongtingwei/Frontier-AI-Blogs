# GraphCast: a faster, more accurate AI model for global weather forecasting

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-11-14

The blog introduces GraphCast, published in Science: a graph neural network (GNN) model trained on four decades of ERA5 reanalysis data from ECMWF, forecasting temperature, wind, pressure and other variables at 0.25-degree resolution (about 28km at the equator), rolled forward in 6-hour steps up to 10 days. It outperformed the gold-standard HRES on over 90% of 1380 test variables and lead times (99.7% within the troposphere), and generates a 10-day forecast in under a minute on a single TPU v4 versus hours on supercomputers for HRES. The code is open sourced, and ECMWF is running a live experiment on its website.

## Practical use

Researchers can learn the ML-based forecasting architecture (GNN; inputs require only the weather states 6 hours ago and now), benchmark comparisons against NWP, and extended applications in cyclone tracking, atmospheric rivers, and extreme heat identification; the open-source code can be reused directly.

## Evidence and limitations

Performance figures come from the paper's specified test evaluations; GraphCast's training relies on ERA5 reanalysis data (itself built on traditional NWP), its severe-event identification was not explicitly trained but discovered in post-hoc analysis, and adaptation to evolving climate patterns depends on future data quality.

[Source](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting)
