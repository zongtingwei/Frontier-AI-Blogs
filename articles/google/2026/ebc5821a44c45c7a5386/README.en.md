# WeatherNext: AI Model Achieves Breakthrough in Forecasting Cyclones

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-06

A paper published in Nature shows Google's WeatherNext AI model achieved state-of-the-art accuracy in predicting cyclone track, intensity, and wind structure: its three-day forecasts match what prior models could provide for only the next two days, gaining on average more than 24 hours of lead time — equivalent to a decade of meteorological progress by trends over the past 20 years. A single model predicts both track and intensity, needing only 28x28km resolution data (100x coarser than traditional models), and uses Functional Generative Networks to generate 1,000-member ensembles, producing a 15-day forecast in under a minute on a TPU. During the 2025 hurricane season, the model helped the National Hurricane Center forecast Hurricane Melissa's rapid intensification and landfall in Jamaica.

## Practical use

Meteorological researchers and forecasting agencies can learn the technical approach of unifying cyclone track and intensity forecasting in a single model, the training data composition (nearly 20TB of atmospheric data plus the IBTrACS database of nearly 5,000 historical storms), and use the open-sourced code, weights, and a WeatherNext 2-mini Colab demo.

## Evidence and limitations

Accuracy claims are based on retrospective evaluation of 2023–2024 historical cyclones; operational forecasts and warnings should follow national meteorological agencies. Why the model is so accurate at low resolution remains an open research question.

[Source](https://deepmind.google/blog/weathernext-ai-model-achieves-breakthrough-in-forecasting-cyclones)
