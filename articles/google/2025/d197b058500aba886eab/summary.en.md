---
article_id: d197b058500aba886eab
source_content_hash: ba5fd04d717bd7f18666b14e2b1f67c9d25bc57e37fcbd52ab7cf85e2487749c
source_summary_hash: 52fdb12201c165f109c1cb607478746bb0bc623d7f66c40a9766ed9dc1f897db
generated_at: '2026-11-16T12:48:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: makes predictions about cyclone path, size and intensity at unprecedented
  speeds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:16+00:00'
  input_hash: 6839877c3e920b537d26ff600c1b030a6733375505263685d2a3fda7199cffe7
---

# Using AI to Track and Predict Cyclones: Experimental Model and Weather Lab

Google DeepMind and Google Research introduce an experimental cyclone prediction model that, unlike traditional supercomputer-based physics simulation, uses a one-step probabilistic model producing 50 possible outcomes, predicting cyclone path, size and intensity at unprecedented speed. According to preliminary internal evaluations it shows state-of-the-art accuracy for track and intensity, and it captured the paths of Cyclones Jude and Ivone in the Indian Ocean almost seven days before they formed. Forecasts are shared with experts including the National Hurricane Center via the Weather Lab platform, with an 'expert mode' for exploring potential cyclones before cyclogenesis.

## Practical use

Learn the training approach (general weather plus sparse cyclone-specific data), the one-step probabilistic design, and how close collaboration with forecasters shaped product features.

## Evidence and limitations

Accuracy claims come from preliminary internal evaluations; the model is experimental and the blog offers no full validation against operational forecasts, and cyclogenesis predictions are probabilistic explorations rather than deterministic forecasts.

[Source](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weather-lab-ai-cyclone-prediction-tracking)
