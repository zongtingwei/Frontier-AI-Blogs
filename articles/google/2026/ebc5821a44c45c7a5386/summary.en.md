---
article_id: ebc5821a44c45c7a5386
source_content_hash: 574583f339c9ad0023bdcbe3ac9b37d5bd487e1fdac0698e972b086ed2f90f7a
source_summary_hash: f1eac00f8ab789a65075e3211e3b4144a3a433a3da4b705ca088d6d76271f096
generated_at: '2026-11-16T11:07:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: gains more than a full day (24 hours) of lead time advantage for predicting
  cyclone tracks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  input_hash: c439d18134baa324ece75626128aab7b46412157477e657b3bceb6db57ea96ee
---

# WeatherNext: AI Model Achieves Breakthrough in Forecasting Cyclones

A paper published in Nature shows Google's WeatherNext AI model achieved state-of-the-art accuracy in predicting cyclone track, intensity, and wind structure: its three-day forecasts match what prior models could provide for only the next two days, gaining on average more than 24 hours of lead time — equivalent to a decade of meteorological progress by trends over the past 20 years. A single model predicts both track and intensity, needing only 28x28km resolution data (100x coarser than traditional models), and uses Functional Generative Networks to generate 1,000-member ensembles, producing a 15-day forecast in under a minute on a TPU. During the 2025 hurricane season, the model helped the National Hurricane Center forecast Hurricane Melissa's rapid intensification and landfall in Jamaica.

## Practical use

Meteorological researchers and forecasting agencies can learn the technical approach of unifying cyclone track and intensity forecasting in a single model, the training data composition (nearly 20TB of atmospheric data plus the IBTrACS database of nearly 5,000 historical storms), and use the open-sourced code, weights, and a WeatherNext 2-mini Colab demo.

## Evidence and limitations

Accuracy claims are based on retrospective evaluation of 2023–2024 historical cyclones; operational forecasts and warnings should follow national meteorological agencies. Why the model is so accurate at low resolution remains an open research question.

[Source](https://deepmind.google/blog/weathernext-ai-model-achieves-breakthrough-in-forecasting-cyclones)
