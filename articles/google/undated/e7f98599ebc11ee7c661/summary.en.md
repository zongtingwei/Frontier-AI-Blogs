---
article_id: e7f98599ebc11ee7c661
source_content_hash: 4f6c60bafd65bf7f746a56ca3014898f82534215593175a9c912630bb132f01d
source_summary_hash: 4f4603b2789382eb78d9a61de01a89d84d1cd9886b9c44f4c1fb7b886dea6258
generated_at: '2026-11-16T15:51:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: predicts hundreds of weather variables, over 10 days at 0.25° resolution
  globally, in under one minute
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: cf87cfaa981f2da65218d1e10a21a30a37145ad6944cc074fec7db7e6666e99e
---

# Learning Skillful Medium-Range Global Weather Forecasting (GraphCast)

GraphCast is a machine-learning medium-range forecasting model trained directly on ECMWF ERA5 reanalysis data. It uses an encode-process-decode graph neural network (~36.7 million parameters) that takes the two most recent weather states on a 0.25° grid (about 28 km at the equator) across 37 pressure levels and predicts the next 6-hour state autoregressively out to 10 days, running in under one minute on a single Google Cloud TPU v4. Trained on 1979–2017 ERA5 data with a curriculum that grows autoregressive steps from 1 to 12 (MSE loss, ~4 weeks on 32 TPUs), it beat the then most accurate operational deterministic system, HRES, on 90.3% of 1380 verification targets (89.9% significantly, p≤0.05), improved tropical cyclone tracks (18 h–4.75 d), atmospheric river IVT (~25% at short lead times, ~10% at long), and extreme temperature forecasts (better precision-recall than HRES at 5 and 10 days, worse at 12 hours), and outperformed Pangu-Weather on 99.2% of 252 targets. Excluding 50/100 hPa levels raised the advantage to 99.7%; MSE training makes long-lead forecasts blurry (between deterministic and ensemble-mean); retraining on more recent data further improved 2021 test performance; the authors position GraphCast as a complement, not replacement, for traditional NWP.

## Practical use

Provides the full technical basis for GNN-based global forecasting: architecture design (multi-scale icosahedral mesh, autoregressive curriculum), fair evaluation protocols against NWP (HRES-fc0 baseline, assimilation-window alignment), and detailed error analysis by variable, level, and region. Code and weights were publicly released on GitHub at the time, enabling reproduction and follow-up research.

## Evidence and limitations

GraphCast is deterministic; MSE training blurs long-lead forecasts and does not capture probabilistic uncertainty of extreme events, with probabilistic/ensemble forecasting flagged as key future work. It is weaker than HRES at low stratospheric levels (~50 hPa) and high-altitude regions for unclear reasons, precipitation was not an optimization target so its evaluation is not a performance claim, and results are offline retrospective comparisons against archived ERA5/HRES data (mainly from 2018) rather than real-time operations, with severe-event evaluation depending on tracking algorithms and thus being reference research findings.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/Learning_skillful_medium-range_global_weather_forecasting.pdf)
