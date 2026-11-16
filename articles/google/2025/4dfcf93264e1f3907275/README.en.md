# FGN: Joint Probabilistic Weather Forecasting Trained on Marginal Distributions

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2141e6fe9b314143a2fe3655f6d41e74e804c573de4987e7e94b16faf313e16e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-13

Google DeepMind's technical report introduces FGN (functional generative networks), a probabilistic ensemble weather forecasting method. It uses an ensemble of 4 independently trained models to capture epistemic uncertainty, with aleatoric uncertainty represented by 32-dimensional noise vectors injected through conditional normalization layers; models are trained only with a marginal CRPS (fair estimator) loss per location, yet capture spatial and cross-variable joint structure in 15-day forecasts at 0.25° resolution and 6-hour steps. Training uses ERA5 pretraining plus HRES-fc0 fine-tuning (trained through 2022, tested on 2023), outperforming GenCast across CRPS, RMSE, ensemble calibration, spatially pooled CRPS, derived quantities, and tropical cyclone tracks (average CRPS improvement 6.5%, RMSE improvement 5.8%, cyclone tracks roughly 24 hours ahead at 3-5.5 day lead times, all p<0.05), with a 10.8% average CRPS improvement over ENS. A single 15-day trajectory takes about 1 minute of inference, 8x faster than GenCast; the report also notes defects such as honeycomb-like high-frequency artifacts and instability for some training seeds.

## Practical use

Useful for learning an ensemble forecasting modeling approach that acquires joint distribution structure using only marginal CRPS losses, and for its detailed comparison with the diffusion model GenCast on architecture, training stages, and evaluation metrics (CRPS, spread-skill, REV, spectral analysis, cyclone tracking), informing probabilistic weather model design.

## Evidence and limitations

Results rely on the report's own 2023 HRES-fc0 test set and self-reported metrics; the ENS comparison involves different ensemble member counts and independence assumptions that do not strictly hold. Precipitation was removed from main figures due to questionable ground-truth quality; some cyclone track improvements come from the 6-hour step size combined with the TempestExtremes tracker; and a direct cyclone prediction extension is only an internal preliminary evaluation without full validation.

[Source](https://arxiv.org/pdf/2506.10772)
