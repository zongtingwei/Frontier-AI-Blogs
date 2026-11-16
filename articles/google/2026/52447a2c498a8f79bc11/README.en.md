# WeatherNext 3: Increasing resolution and performance of global weather models with raw observations

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/111cd32ff40ca75dcb2a765d70865b8d74fecb22defe7b2f018860383e978c89.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-04

Google DeepMind's technical report introduces WeatherNext 3 (WN3), a global probabilistic weather forecasting model built on an encode-process-decode architecture with Functional Generative Networks (FGN), which extends WN2 by directly ingesting and predicting raw observational data. Inputs include ERA5 (from 1959), HRES-fc0-5 analyses, and 11-channel 0.1° hourly geostationary satellite mosaics, with training targets adding PARDIG satellite precipitation estimates, NASA IMERG, tropical cyclones (IBTrACS), and surface station observations (METAR, Mesonet, ICOADS). The model initializes hourly using low-latency satellite data, outputs single-level variables at 0.1° hourly resolution, and adds a station head that predicts 2m temperature and dew point anywhere via metadata such as elevation and land-sea masks. The model was scaled up (latent 768→1024, mesh transformer 24→32 layers), trained with a multi-stage resolution-increasing curriculum and epistemic dropout, and generates 15-day, 64-member ensembles optimized with marginal CRPS. Evaluation over all of 2024 plus real-time July-August 2026 testing shows WN3 beats WN2 and ECMWF AIFS ENS v2 on most analysis metrics; the station head cuts 2m temperature CRPS at unseen stations by up to ~30% vs WN2 early lead times and ~40% vs ENS; the PARDIG precipitation head reduces CRPS by up to ~60%, ~30%, and ~10% vs WN2/ENS on IMERG, MRMS, and rain gauges respectively; hourly initialization yields a ~2-3 hour operational latency advantage; and cyclone track and intensity MAE improve slightly over WN2.

## Practical use

The report details the architecture (multi-resolution encoders/decoders, continuous station query head), full input/output data tables, a 10-stage training curriculum with hyperparameters, compute costs (~6.7 days per seed, roughly 4.8 TPUv4 + 8.9 TPU7x chip-years), and evaluation protocols (CRPS, Brier score, reliability diagrams, pooled CRPS, latency-corrected evaluation), making it useful for anyone researching probabilistic ensemble forecasting, multimodal training strategies, or replacing post-processing pipelines with direct use of observations.

## Evidence and limitations

Main evaluation uses HRES-fc0 as ground truth, which shares provenance with training/initialization data and is not fully independent; IMERG is not independent of WN3, and AIFS ENS evaluation is affected by interpolation and ground-truth choices. Real-time evaluation covers only six weeks (July 1 to August 11, 2026), precipitation results are noisy, the report warns against over-reading small-sample signals, extreme precipitation (>4mm/6h) was not evaluated, WN3 is more under-spread than WN2 on intensity and wind-radius, single samples show hexagonal grid artifacts and temporal discontinuities at 6-hour boundaries, the station head is weakly constrained in sparsely observed regions like Antarctica, and the cdir variable performs anomalously poorly and is not released externally.

[Source](https://arxiv.org/pdf/2609.03582)
