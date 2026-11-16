# Weather Lab: An Experimental AI Cyclone Prediction Platform with NHC Partnership

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-12

The blog introduces Weather Lab, an interactive website from Google DeepMind and Google Research featuring a new experimental cyclone model based on stochastic neural networks that predicts cyclone formation, track, intensity, size and shape, generating 50 possible scenarios up to 15 days ahead. The model is trained jointly on a global reanalysis dataset and a specialized database of nearly 5,000 observed cyclones from the past 45 years; in 2023-2024 tests over the North Atlantic and East Pacific, its 5-day track predictions were on average 140 km closer to true cyclone locations than ECMWF's ENS — comparable to ENS 3.5-day accuracy — and intensity predictions outperformed the average error of NOAA's HAFS regional model. The platform partners with the U.S. National Hurricane Center for scientific validation, and CIRA assessed it as having comparable or greater skill than the best operational models for track and intensity.

## Practical use

Understand the trade-off where global low-resolution models excel at track and regional high-resolution models at intensity, and how a single AI model improves both; the platform offers over two years of historical predictions for download and backtesting, useful for meteorological research and external evaluation.

## Evidence and limitations

Weather Lab is a research tool; live predictions come from models still under development and are not official warnings, which should come from local meteorological agencies; internal evaluations used NHC best-tracks with 2023-2024 test years, and real-time validation during the 2025 hurricane season remains to be confirmed; results are self-reported.

[Source](https://deepmind.google/blog/how-were-supporting-better-tropical-cyclone-prediction-with-ai)
