# FGN: Joint Probabilistic Weather Forecasting Trained from Marginals

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/18cbc55ef3457377353b13fdc565950e58d04ffebc8a1eb0b3f359d7cc64fac7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-12

This technical report describes FGN (functional generative networks), a probabilistic ensemble weather forecasting method from Google DeepMind. FGN uses an ensemble of 4 independently trained models (~180M parameters each) to capture epistemic uncertainty and injects a 32-dimensional global noise vector in conditional normalization layers to capture aleatoric uncertainty; trained only on per-location (fair) CRPS, it nonetheless produces ensemble forecasts with joint spatial structure. The model is pretrained on ERA5 and fine-tuned on HRES-fc0 (with up to 8 autoregressive rollout steps), generating 15-day forecasts at 0.25° resolution with 6-hour steps. Tested on 2023 HRES-fc0: CRPS beats GenCast on 99.9% of targets (average improvement 6.5%, up to 18%), ensemble-mean RMSE wins on all targets (average 5.8%), spatially pooled CRPS improves 8.7%/7.5%, derived quantities like 10m wind speed and z300−z500 improve 4.8% and 7.8%, and tropical cyclone track errors are significantly lower (p<0.05), averaging roughly a 24-hour advantage at 3–5.5 day lead times. A single 15-day trajectory generates in under 1 minute on one TPU v5p, 8x faster than GenCast.

## Practical use

It offers a generative modeling approach that learns good joint distributions using only marginal CRPS loss, serving as a reference for probabilistic ensemble forecasting and uncertainty modeling. The report provides full training stages, hyperparameters, ablations (model scale, ensemble size, autoregressive training), and evaluation protocols (CRPS, spread-skill, REV, pooled CRPS, power spectra, cyclone tracking) to support reproduction and comparison.

## Evidence and limitations

Results use 2023 HRES-fc0 as ground truth with training/evaluation data from ECMWF reanalysis/analysis fields, not independent observational validation; FGN and GenCast ensembles are not fully independent, and the authors note some CRPS estimators have limited applicability. The report acknowledges 'honeycomb' grid artifacts (especially in low-level specific humidity), high-frequency power spectrum anomalies for some variables, an unstable training seed that had to be discarded and retrained, a partial cyclone-track advantage from the 6-hour step size favoring the TempestExtremes tracker, and that a cyclone-direct version was only preliminarily evaluated internally.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/how-we-re-supporting-better-tropical-cyclone-prediction-with-ai/skillful-joint-probabilistic-weather-forecasting-from-marginals.pdf)
