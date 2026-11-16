# WeatherNext 2 Released: Google's Most Advanced Weather Forecasting Model

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-17

Google DeepMind and Google Research introduce WeatherNext 2, officially described as their most advanced and efficient forecasting model: it generates forecasts 8x faster with resolution down to 1 hour, and each prediction runs in under a minute on a single TPU, producing hundreds of possible scenarios from one starting point. The core is a Functional Generative Network (FGN) approach that injects noise in function space, trained only on marginals yet skillful at forecasting joints. Official figures show it surpasses the previous WeatherNext model on 99.9% of variables (temperature, wind, humidity) and lead times (0-15 days). Data is available in Earth Engine and BigQuery, an early access program runs on Vertex AI, and the technology now supports Search, Gemini, Pixel Weather and the Maps Platform Weather API.

## Practical use

Learn how FGN generates ensemble probabilistic forecasts and applies to joint predictions such as heat regions and wind farm power output, plus entry points for accessing forecast data.

## Evidence and limitations

Performance comparisons are officially reported CRPS evaluations against Google's own WeatherNext Gen; the blog provides no third-party model comparisons.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weathernext-2)
