---
article_id: 68697d8b4a8e1c1514e1
source_content_hash: fc6863a122b89a9566af071edea87dc4c7497e0bd37dd926b694d08b8cfb2c77
source_summary_hash: 805ae2a1fc26c7b2658d49649b00a8e187dbf61a18408041186852d3424701cc
generated_at: '2026-11-16T12:48:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generates hourly forecasts at multiple spatial resolutions, maintaining
  physical consistency from broad global wind patterns
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:32+00:00'
  input_hash: a18fa2ff3a0f81ce1220d7a7b7f81af2e9038b2efc14375c9e6403385035df1c
---

# Introducing WeatherNext 3, our most advanced and accurate global weather AI model

The blog introduces WeatherNext 3 from Google DeepMind and Google Research, described as the most advanced and accurate global weather model to date according to independent live evaluations by Brightband. Learning directly from live geostationary satellite data, it produces hourly forecasts: key surface variables like temperature and moisture at 5-kilometer resolution, other surface variables at 10 kilometers, and atmospheric variables at 25 kilometers — roughly five times sharper overall than WeatherNext 2 (25-kilometer grid, 6-hour increments). The model also trains directly on sparse weather station observations for local detail, improves precipitation forecasting using NASA IMERG and satellite radar reanalysis data (the blog reports up to 60% CRPS improvement against IMERG at early lead times), and adds renewable-energy forecasts such as 100-meter wind speeds.

## Practical use

Details the model's technical architecture (FGN mesh transformer, live satellite input), resolution and frequency improvements, and access paths via BigQuery, Earth Engine, and Google products — useful for weather-data applications and energy planning.

## Evidence and limitations

Precipitation accuracy gains are officially reported against baselines chosen by the authors; the official statement acknowledges the atmosphere remains inherently unpredictable, and official forecasts and severe weather warnings should come from local meteorological agencies; availability plans are subject to rollout.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3)
