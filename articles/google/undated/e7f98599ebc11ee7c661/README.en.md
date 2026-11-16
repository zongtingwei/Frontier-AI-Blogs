# Learning Skillful Medium-Range Global Weather Forecasting (GraphCast)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7c3248def9f28373681fafbca13e70ceede7653c9d3fd33d4e4e8b660f404303.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

GraphCast is a machine-learning medium-range forecasting model trained directly on ECMWF ERA5 reanalysis data. It uses an encode-process-decode graph neural network (~36.7 million parameters) that takes the two most recent weather states on a 0.25° grid (about 28 km at the equator) across 37 pressure levels and predicts the next 6-hour state autoregressively out to 10 days, running in under one minute on a single Google Cloud TPU v4. Trained on 1979–2017 ERA5 data with a curriculum that grows autoregressive steps from 1 to 12 (MSE loss, ~4 weeks on 32 TPUs), it beat the then most accurate operational deterministic system, HRES, on 90.3% of 1380 verification targets (89.9% significantly, p≤0.05), improved tropical cyclone tracks (18 h–4.75 d), atmospheric river IVT (~25% at short lead times, ~10% at long), and extreme temperature forecasts (better precision-recall than HRES at 5 and 10 days, worse at 12 hours), and outperformed Pangu-Weather on 99.2% of 252 targets. Excluding 50/100 hPa levels raised the advantage to 99.7%; MSE training makes long-lead forecasts blurry (between deterministic and ensemble-mean); retraining on more recent data further improved 2021 test performance; the authors position GraphCast as a complement, not replacement, for traditional NWP.

## Practical use

Provides the full technical basis for GNN-based global forecasting: architecture design (multi-scale icosahedral mesh, autoregressive curriculum), fair evaluation protocols against NWP (HRES-fc0 baseline, assimilation-window alignment), and detailed error analysis by variable, level, and region. Code and weights were publicly released on GitHub at the time, enabling reproduction and follow-up research.

## Evidence and limitations

GraphCast is deterministic; MSE training blurs long-lead forecasts and does not capture probabilistic uncertainty of extreme events, with probabilistic/ensemble forecasting flagged as key future work. It is weaker than HRES at low stratospheric levels (~50 hPa) and high-altitude regions for unclear reasons, precipitation was not an optimization target so its evaluation is not a performance claim, and results are offline retrospective comparisons against archived ERA5/HRES data (mainly from 2018) rather than real-time operations, with severe-event evaluation depending on tracking algorithms and thus being reference research findings.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/Learning_skillful_medium-range_global_weather_forecasting.pdf)
