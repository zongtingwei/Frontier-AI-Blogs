---
article_id: 52447a2c498a8f79bc11
source_content_hash: 1a19f47d6b9f7e93874881256d518b1706d4ebbf00346f54a77034f7ad75f8f8
source_summary_hash: cf40904f1a08d50658667072f3097b6aa1b1a2df50bfc52ad051e6c861d48408
generated_at: '2026-12-16T04:07:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: WeatherNext 3 addresses these shortcomings and establishes a new state-of-the-art
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: 958fee5e0880d5cf94ccd4d2508877a5c3fa67717e8cf47397312121b5cffebe
---

# WeatherNext 3: Increasing resolution and performance of global weather models with raw observations

Google DeepMind's technical report introduces WeatherNext 3 (WN3), an AI probabilistic ensemble global weather forecasting model built on an encode-process-decode architecture with Functional Generative Networks, trained with CRPS as the objective. It produces 15-day, 64-member ensembles and improves on WN2 by directly assimilating low-latency geostationary satellite mosaics (SatWeave) for hourly initialization, raising single-level variables to 0.1° and hourly resolution (including solar radiation and cloud cover), and expanding training targets to satellite-retrieved precipitation (PARDIG and IMERG), tropical cyclones, and sparse station observations; a station head with metadata such as elevation forecasts 2m temperature and dew point at arbitrary locations and times, notably outperforming WN2 and ECMWF ENS on unseen stations. Evaluations show upper-air variables improve about 5% over WN2 (roughly 6 hours of lead time); the PARDIG precipitation head's early lead-time CRPS against IMERG/MRMS/rain gauges drops by up to 60%/30%/10%; and in real-time evaluation during July-August 2026, upper-air variables average roughly 10% improvement over AIFS ENS v2 in the first week. The model uses ERA5 (from 1959) and HRES-fc0-5 as analysis data, is trained via multi-stage curriculum to 0.1°, and maintains ensemble spread through epistemic dropout.

## Practical use

The report details the concrete architecture, multimodal data fusion, training curriculum, and evaluation protocol of a state-of-the-art AI global ensemble model; its hourly initialization, continuous station-query output, and direct-observation training offer references for weather AI modeling, precipitation and tropical cyclone forecast evaluation, and integrated post-processing design, while documentation of engineering details (pseudo-station padding, input dropout, output clipping) aids reproducing similar systems.

## Evidence and limitations

Main evaluations use HRES-fc0 and other analyses as ground truth, which share provenance with WN3's training data and are not fully independent; IMERG serves both as a target and partial evaluation truth, and the 6-week July-August 2026 real-time evaluation has a small sample the authors caution against over-interpreting. Extreme precipitation (above 4 mm/6h) was not evaluated; hexagonal grid artifacts and temporal discontinuities at 6-hour steps appear in individual members (statistics like the median are largely clean); cyclone intensity and size forecasts are more under-spread than WN2, which the authors attribute to the larger model overfitting cyclone variables; the Antarctic station head is under-constrained due to missing observations; a 0.1° grid alignment bug in PARDIG training caused regional biases; and WN3 is an experimental system whose forecasts, per the report, do not constitute official hazard warnings.

[Source](https://arxiv.org/pdf/2609.03582)
