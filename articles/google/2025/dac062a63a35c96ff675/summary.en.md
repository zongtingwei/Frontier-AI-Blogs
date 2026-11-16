---
article_id: dac062a63a35c96ff675
source_content_hash: 4bf6fbb454cad2236c957e0325fd0d1b291f51fa1b4638c0f308b5f96819dd76
source_summary_hash: 98e2a00b674c818f19e972c6bd4681f540787d557a2b630159ac08a6c1b8134d
generated_at: '2026-11-16T12:48:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: can generate forecasts 8x faster and with resolution up to 1-hour
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:27+00:00'
  input_hash: b2f0d2ea801c633bb6b6ec541cea68912024bab20b7ff9cd36533726ddd4746b
---

# WeatherNext 2 Released: Google's Most Advanced Weather Forecasting Model

Google DeepMind and Google Research introduce WeatherNext 2, officially described as their most advanced and efficient forecasting model: it generates forecasts 8x faster with resolution down to 1 hour, and each prediction runs in under a minute on a single TPU, producing hundreds of possible scenarios from one starting point. The core is a Functional Generative Network (FGN) approach that injects noise in function space, trained only on marginals yet skillful at forecasting joints. Official figures show it surpasses the previous WeatherNext model on 99.9% of variables (temperature, wind, humidity) and lead times (0-15 days). Data is available in Earth Engine and BigQuery, an early access program runs on Vertex AI, and the technology now supports Search, Gemini, Pixel Weather and the Maps Platform Weather API.

## Practical use

Learn how FGN generates ensemble probabilistic forecasts and applies to joint predictions such as heat regions and wind farm power output, plus entry points for accessing forecast data.

## Evidence and limitations

Performance comparisons are officially reported CRPS evaluations against Google's own WeatherNext Gen; the blog provides no third-party model comparisons.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weathernext-2)
