---
article_id: 4dfcf93264e1f3907275
source_content_hash: 249eff2ab1381a85650bcb470c44b26e1112a82d0ce0b22f6d820ac1c479549c
source_summary_hash: d12ade97e14bd04f1df67905aa769270fb881fcbecbcc9f1d3d152f999bd45ce
generated_at: '2026-12-16T04:08:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "trained directly to minimize the continuous rank probability\n   \
  \                                      score (CRPS) of per-location forecasts"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: 6e9d3478808b21e7f7176bfadce0ed5cfa26dd943e5b52693fb95348a535a8ae
---

# Skillful joint probabilistic weather forecasting from marginals

A Google DeepMind technical report introduces Functional Generative Networks (FGN) for global medium-range ensemble probabilistic forecasting. FGN uses four independently trained models (deep ensembles) for epistemic uncertainty, while aleatoric uncertainty is captured by injecting low-dimensional (32-d) noise into conditional normalization layers—equivalent to sampling perturbations in parameter space. Training uses only per-location marginal fair CRPS loss, with staged ERA5 pretraining followed by autoregressive fine-tuning (up to 8 steps) on HRES-fc0. The architecture is a GenCast-like GNN encoder plus graph transformer processor but larger (~180M parameters, latent dim 768, 24 layers), generating 15-day forecasts at 6-hour steps. On the 2023 HRES-fc0 test year, FGN beats GenCast on 99.9% of CRPS targets (average 6.5% better), with ensemble-mean RMSE better across the board (5.8% on average), spatially pooled CRPS improvements of 8.7%/7.5%, tropical cyclone track errors at 3–5.5 day lead times roughly equivalent to a 24-hour head start (p<0.05), and over 10% average CRPS improvement over ENS. Generating one 15-day trajectory takes under 1 minute on a single TPU v5p, about 8x faster than GenCast. The report also discusses limitations such as honeycomb grid artifacts and unstable rollouts from occasional bad training seeds.

## Practical use

Useful for understanding how joint spatial structure can be captured via low-dimensional parameter-space noise despite training only on marginal CRPS loss, and for comparing against GenCast and ENS on deterministic, probabilistic, extreme-weather REV, and cyclone track metrics, including ablations of model size, ensembling, and autoregressive training—directly relevant to ensemble forecast model design and evaluation.

## Evidence and limitations

Results are self-reported evaluations on ERA5/HRES-fc0 with a 2023 test year, IBTrACS cyclone ground truth, and the TempestExtremes tracker, not independent operational validation; some track improvement stems from the 6-hour timestep (a 12h ablation is included). Other caveats include honeycomb artifacts, unstable rollouts from bad seeds, no significant advantage in some REV scenarios, imperfect independence assumptions in the FGN-vs-ENS CRPS estimator, and precipitation relegated to the appendix due to questionable ground truth.

[Source](https://arxiv.org/pdf/2506.10772)
