# Skillful joint probabilistic weather forecasting from marginals

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/96d4df3e8696f59686869a017a84f031a558a09d4c8f974dcc34ef872ccb6ac4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-12

A Google DeepMind technical report introduces Functional Generative Networks (FGN) for global medium-range ensemble probabilistic forecasting. FGN uses four independently trained models (deep ensembles) for epistemic uncertainty, while aleatoric uncertainty is captured by injecting low-dimensional (32-d) noise into conditional normalization layers—equivalent to sampling perturbations in parameter space. Training uses only per-location marginal fair CRPS loss, with staged ERA5 pretraining followed by autoregressive fine-tuning (up to 8 steps) on HRES-fc0. The architecture is a GenCast-like GNN encoder plus graph transformer processor but larger (~180M parameters, latent dim 768, 24 layers), generating 15-day forecasts at 6-hour steps. On the 2023 HRES-fc0 test year, FGN beats GenCast on 99.9% of CRPS targets (average 6.5% better), with ensemble-mean RMSE better across the board (5.8% on average), spatially pooled CRPS improvements of 8.7%/7.5%, tropical cyclone track errors at 3–5.5 day lead times roughly equivalent to a 24-hour head start (p<0.05), and over 10% average CRPS improvement over ENS. Generating one 15-day trajectory takes under 1 minute on a single TPU v5p, about 8x faster than GenCast. The report also discusses limitations such as honeycomb grid artifacts and unstable rollouts from occasional bad training seeds.

## Practical use

Useful for understanding how joint spatial structure can be captured via low-dimensional parameter-space noise despite training only on marginal CRPS loss, and for comparing against GenCast and ENS on deterministic, probabilistic, extreme-weather REV, and cyclone track metrics, including ablations of model size, ensembling, and autoregressive training—directly relevant to ensemble forecast model design and evaluation.

## Evidence and limitations

Results are self-reported evaluations on ERA5/HRES-fc0 with a 2023 test year, IBTrACS cyclone ground truth, and the TempestExtremes tracker, not independent operational validation; some track improvement stems from the 6-hour timestep (a 12h ablation is included). Other caveats include honeycomb artifacts, unstable rollouts from bad seeds, no significant advantage in some REV scenarios, imperfect independence assumptions in the FGN-vs-ENS CRPS estimator, and precipitation relegated to the appendix due to questionable ground truth.

[Source](https://arxiv.org/pdf/2506.10772)
