---
article_id: 52447a2c498a8f79bc11
source_content_hash: 167167d1598879051fb613d8abb0b77929cb6d7e3cb0f8a2fd4eb8939e7c1221
source_summary_hash: 8d29dca38cceb0e10244680c56890f068c41704de6a00a8028a09cb8603ce9d0
generated_at: '2026-11-16T15:49:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: WN3 is based on an encode-process-decode architecture and leverages
  the Functional Generative
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 7103a3caf3ac6f75f4480933f95be3ed0465db6b989b599182df8efe675689f6
---

# WeatherNext 3: Increasing resolution and performance of global weather models with raw observations

Google DeepMind's technical report introduces WeatherNext 3 (WN3), a global probabilistic weather forecasting model built on an encode-process-decode architecture with Functional Generative Networks (FGN), which extends WN2 by directly ingesting and predicting raw observational data. Inputs include ERA5 (from 1959), HRES-fc0-5 analyses, and 11-channel 0.1° hourly geostationary satellite mosaics, with training targets adding PARDIG satellite precipitation estimates, NASA IMERG, tropical cyclones (IBTrACS), and surface station observations (METAR, Mesonet, ICOADS). The model initializes hourly using low-latency satellite data, outputs single-level variables at 0.1° hourly resolution, and adds a station head that predicts 2m temperature and dew point anywhere via metadata such as elevation and land-sea masks. The model was scaled up (latent 768→1024, mesh transformer 24→32 layers), trained with a multi-stage resolution-increasing curriculum and epistemic dropout, and generates 15-day, 64-member ensembles optimized with marginal CRPS. Evaluation over all of 2024 plus real-time July-August 2026 testing shows WN3 beats WN2 and ECMWF AIFS ENS v2 on most analysis metrics; the station head cuts 2m temperature CRPS at unseen stations by up to ~30% vs WN2 early lead times and ~40% vs ENS; the PARDIG precipitation head reduces CRPS by up to ~60%, ~30%, and ~10% vs WN2/ENS on IMERG, MRMS, and rain gauges respectively; hourly initialization yields a ~2-3 hour operational latency advantage; and cyclone track and intensity MAE improve slightly over WN2.

## Practical use

The report details the architecture (multi-resolution encoders/decoders, continuous station query head), full input/output data tables, a 10-stage training curriculum with hyperparameters, compute costs (~6.7 days per seed, roughly 4.8 TPUv4 + 8.9 TPU7x chip-years), and evaluation protocols (CRPS, Brier score, reliability diagrams, pooled CRPS, latency-corrected evaluation), making it useful for anyone researching probabilistic ensemble forecasting, multimodal training strategies, or replacing post-processing pipelines with direct use of observations.

## Evidence and limitations

Main evaluation uses HRES-fc0 as ground truth, which shares provenance with training/initialization data and is not fully independent; IMERG is not independent of WN3, and AIFS ENS evaluation is affected by interpolation and ground-truth choices. Real-time evaluation covers only six weeks (July 1 to August 11, 2026), precipitation results are noisy, the report warns against over-reading small-sample signals, extreme precipitation (>4mm/6h) was not evaluated, WN3 is more under-spread than WN2 on intensity and wind-radius, single samples show hexagonal grid artifacts and temporal discontinuities at 6-hour boundaries, the station head is weakly constrained in sparsely observed regions like Antarctica, and the cdir variable performs anomalously poorly and is not released externally.

[Source](https://arxiv.org/pdf/2609.03582)
