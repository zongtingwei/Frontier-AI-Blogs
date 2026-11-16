---
article_id: 04c9079e2b5a2592bddb
source_content_hash: 4116009789d9ed1faf87985f836a322f68fd692944fd20cb93dd4e500f4f91fa
source_summary_hash: 5f42efcf73b2f90db0ffa87689fc20b3ff4fed957b74308d0d702cf907b83e79
generated_at: '2026-11-16T15:49:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: shows that PARDIG consistently outperforms IMERG V07 (Final and Early),
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 9d75d34dd3be9442e9cac6bab1e768e960378643e73bee0f7aabc893e0a5de30
---

# PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations

PARDIG is a graph-mesh transformer framework that uses ECMWF HRES atmospheric analyses and geostationary multispectral imagery (SatWeave, 11 channels, 30-minute) as dense inputs, trained to predict sparse high-quality precipitation-rate observations from the GPM CORRA dual-frequency radar, with no ground radar or gauge data during training. It outputs a probability distribution over 14 precipitation intensity bins via a continuous coordinate query head, converted to deterministic rain rates via calibrated exceedance thresholds. PARDIG-NRT delivers global fields at 0.1° and 15-minute resolution from 2016 with ~2-8 hour end-to-end latency; PARDIG-LR extends the record to 1999 using ERA5, GridSat-B1, and passive microwave radiometers, with stable interannual means after 2008 but distribution shift before 2008 due to sparse satellite observations. Evaluated against MRMS, EURADCLIM, JMA Radar-AMeDAS, and 36,678 ground stations, PARDIG reportedly outperforms IMERG V07, MSWEP V3, ERA5, and HRES on CSI at all rain-rate thresholds, with the largest gains in heavy precipitation (CONUS 25 mm/h CSI 0.12 vs baseline ≤0.03), beats IMERG Final at 1 mm/h at 89.9% of global stations, shows no degradation on held-out 2024-2025 radar test years, and cuts WeatherNext 3 6-hour precipitation CRPS by ~15% versus an IMERG training target.

## Practical use

Readers can learn the paradigm of sparse spaceborne-radar supervision with dense multimodal inputs and its measured performance; the PARDIG-NRT and PARDIG-LR datasets are openly released under CC BY 4.0 on Google Cloud Storage and Earth Engine for hydrological modeling, extreme-precipitation analysis, and as training targets for weather models.

## Evidence and limitations

Evaluation is limited to regions with independent ground observations; some mid-latitude high-altitude mountain sites underperform IMERG Final, with European Alpine winter precipitation underestimated (possibly related to GPM's limited sensitivity to light snow and drizzle); GPM orbital coverage ends around 67°N/S, leaving polar regions to unconstrained extrapolation; PARDIG-LR has systematic underestimation before 2008. The system is an experimental AI product and the report explicitly states it is not for official disaster warning.

[Source](https://arxiv.org/pdf/2611.13941)
