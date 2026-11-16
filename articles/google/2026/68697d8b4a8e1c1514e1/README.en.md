# Introducing WeatherNext 3, our most advanced and accurate global weather AI model

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-03

The blog introduces WeatherNext 3 from Google DeepMind and Google Research, described as the most advanced and accurate global weather model to date according to independent live evaluations by Brightband. Learning directly from live geostationary satellite data, it produces hourly forecasts: key surface variables like temperature and moisture at 5-kilometer resolution, other surface variables at 10 kilometers, and atmospheric variables at 25 kilometers — roughly five times sharper overall than WeatherNext 2 (25-kilometer grid, 6-hour increments). The model also trains directly on sparse weather station observations for local detail, improves precipitation forecasting using NASA IMERG and satellite radar reanalysis data (the blog reports up to 60% CRPS improvement against IMERG at early lead times), and adds renewable-energy forecasts such as 100-meter wind speeds.

## Practical use

Details the model's technical architecture (FGN mesh transformer, live satellite input), resolution and frequency improvements, and access paths via BigQuery, Earth Engine, and Google products — useful for weather-data applications and energy planning.

## Evidence and limitations

Precipitation accuracy gains are officially reported against baselines chosen by the authors; the official statement acknowledges the atmosphere remains inherently unpredictable, and official forecasts and severe weather warnings should come from local meteorological agencies; availability plans are subject to rollout.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3)
