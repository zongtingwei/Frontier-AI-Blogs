# PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/414396b681ff8f466672d332875d7ce64e3f9bfb3da929f9f68c5d2be36b36fc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-11

PARDIG is a graph-mesh transformer framework that uses ECMWF HRES atmospheric analyses and geostationary multispectral imagery (SatWeave, 11 channels, 30-minute) as dense inputs, trained to predict sparse high-quality precipitation-rate observations from the GPM CORRA dual-frequency radar, with no ground radar or gauge data during training. It outputs a probability distribution over 14 precipitation intensity bins via a continuous coordinate query head, converted to deterministic rain rates via calibrated exceedance thresholds. PARDIG-NRT delivers global fields at 0.1° and 15-minute resolution from 2016 with ~2-8 hour end-to-end latency; PARDIG-LR extends the record to 1999 using ERA5, GridSat-B1, and passive microwave radiometers, with stable interannual means after 2008 but distribution shift before 2008 due to sparse satellite observations. Evaluated against MRMS, EURADCLIM, JMA Radar-AMeDAS, and 36,678 ground stations, PARDIG reportedly outperforms IMERG V07, MSWEP V3, ERA5, and HRES on CSI at all rain-rate thresholds, with the largest gains in heavy precipitation (CONUS 25 mm/h CSI 0.12 vs baseline ≤0.03), beats IMERG Final at 1 mm/h at 89.9% of global stations, shows no degradation on held-out 2024-2025 radar test years, and cuts WeatherNext 3 6-hour precipitation CRPS by ~15% versus an IMERG training target.

## Practical use

Readers can learn the paradigm of sparse spaceborne-radar supervision with dense multimodal inputs and its measured performance; the PARDIG-NRT and PARDIG-LR datasets are openly released under CC BY 4.0 on Google Cloud Storage and Earth Engine for hydrological modeling, extreme-precipitation analysis, and as training targets for weather models.

## Evidence and limitations

Evaluation is limited to regions with independent ground observations; some mid-latitude high-altitude mountain sites underperform IMERG Final, with European Alpine winter precipitation underestimated (possibly related to GPM's limited sensitivity to light snow and drizzle); GPM orbital coverage ends around 67°N/S, leaving polar regions to unconstrained extrapolation; PARDIG-LR has systematic underestimation before 2008. The system is an experimental AI product and the report explicitly states it is not for official disaster warning.

[Source](https://arxiv.org/pdf/2611.13941)
