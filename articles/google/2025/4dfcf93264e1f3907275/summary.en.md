---
article_id: 4dfcf93264e1f3907275
source_content_hash: 743dc7b018034d7b40c7dbbc6a959570c03a2f6b1391949ec015b15757c7acd8
source_summary_hash: 62e7c111ba638637ed9ec978052bd47d14ca07948ddfc2df56be7c6e8b6a715a
generated_at: '2026-11-16T15:49:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: FGN generates ensembles via learned model-perturbations with an ensemble
  of appropriately constrained models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: b00c350c4aef0d65acb95b36ead3dfbf579868f9429f014d64e8cea7fe15373e
---

# FGN: Joint Probabilistic Weather Forecasting Trained on Marginal Distributions

Google DeepMind's technical report introduces FGN (functional generative networks), a probabilistic ensemble weather forecasting method. It uses an ensemble of 4 independently trained models to capture epistemic uncertainty, with aleatoric uncertainty represented by 32-dimensional noise vectors injected through conditional normalization layers; models are trained only with a marginal CRPS (fair estimator) loss per location, yet capture spatial and cross-variable joint structure in 15-day forecasts at 0.25° resolution and 6-hour steps. Training uses ERA5 pretraining plus HRES-fc0 fine-tuning (trained through 2022, tested on 2023), outperforming GenCast across CRPS, RMSE, ensemble calibration, spatially pooled CRPS, derived quantities, and tropical cyclone tracks (average CRPS improvement 6.5%, RMSE improvement 5.8%, cyclone tracks roughly 24 hours ahead at 3-5.5 day lead times, all p<0.05), with a 10.8% average CRPS improvement over ENS. A single 15-day trajectory takes about 1 minute of inference, 8x faster than GenCast; the report also notes defects such as honeycomb-like high-frequency artifacts and instability for some training seeds.

## Practical use

Useful for learning an ensemble forecasting modeling approach that acquires joint distribution structure using only marginal CRPS losses, and for its detailed comparison with the diffusion model GenCast on architecture, training stages, and evaluation metrics (CRPS, spread-skill, REV, spectral analysis, cyclone tracking), informing probabilistic weather model design.

## Evidence and limitations

Results rely on the report's own 2023 HRES-fc0 test set and self-reported metrics; the ENS comparison involves different ensemble member counts and independence assumptions that do not strictly hold. Precipitation was removed from main figures due to questionable ground-truth quality; some cyclone track improvements come from the 6-hour step size combined with the TempestExtremes tracker; and a direct cyclone prediction extension is only an internal preliminary evaluation without full validation.

[Source](https://arxiv.org/pdf/2506.10772)
