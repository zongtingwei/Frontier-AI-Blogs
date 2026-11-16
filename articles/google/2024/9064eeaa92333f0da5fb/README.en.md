# GenCast: An AI Ensemble Weather Model with State-of-the-Art Accuracy

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-04

The blog presents GenCast, published in Nature, a 0.25° resolution diffusion-based ensemble forecasting system trained on four decades of ECMWF ERA5 data, producing 15-day forecasts with 50 or more possible weather trajectories per forecast. Tested on 2019 data, GenCast outperformed ECMWF's ENS on 97.2% of 1320 evaluation targets, rising to 99.8% for lead times beyond 36 hours; a single Google Cloud TPU v5 produces one 15-day forecast in 8 minutes. It also consistently outperformed ENS on extreme heat, strong winds and tropical cyclone tracks, and was more accurate than ENS in a proof-of-principle experiment on global wind farm power predictions.

## Practical use

Understand the value of probabilistic ensemble forecasts, GenCast's quantified advantages over ENS, the 8-minute 15-day forecast efficiency compared to supercomputer-based ensembles, and that model code and weights are released for weather and climate research.

## Evidence and limitations

Evaluation used historical data (trained up to 2018, tested on 2019); wind-power results are from a proof-of-principle experiment; traditional physics models remain essential for training data and initial conditions; official forecasting decisions still rest with weather agencies.

[Source](https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy)
