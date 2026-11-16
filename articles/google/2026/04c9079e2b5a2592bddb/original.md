# PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations

Source: https://arxiv.org/pdf/2611.13941

## Page 1

2026-11-11



                                         PARDIG: Global Precipitation Estimates
                                         Learned from Sparse Satellite Observations
                                         Guy Shalev1* , Stephan Rasp1* , Boris Babenko2* , Andrew El-Kadi1 , Mohammed Alewi Hassen1 , Samier
                                         Merchant1 , Fred Zyda2 , Dominic Masters1 , Ferran Alet1 , Salva Rühling Cachay2 , Ilan Price1 , Akib Uddin2 ,
                                         Nofar Peled Levi1 , Ben Gaiarin1 , Aaron Bell2 , Peter Battaglia1 and Alvaro Sanchez-Gonzalez1*
                                         * Equal contribution, 1 Google DeepMind, 2 Google Research




                                         Estimating precipitation at the global scale is vital for Earth system science and disaster response, yet
                                         observational coverage and measurement precision remain constrained. Existing solutions provide




arXiv:2611.13941v1 [cs.LG] 10 Nov 2026
                                         options that trade off desirable traits such as skill, latency, geographical coverage, temporal coverage,
                                         and spatial and temporal resolution. We present PARDIG, an artificial intelligence framework based
                                         on a spherical graph-mesh transformer architecture that produces near-real-time global precipitation
                                         estimates. PARDIG is trained on dense multi-modal inputs, including atmospheric state analyses and
                                         multi-spectral geostationary satellite imagery, to predict sparse, high-precision precipitation measure-
                                         ments from spaceborne radar. At inference, the trained model is applied densely across the globe at
                                         0.1◦ spatial and 15-minute temporal resolution, producing complete near-real-time precipitation fields
                                         from 2016 to the present, alongside a historical variant extending the record back to 1999. Evaluation
                                         against three independent radar networks (over the US, Europe, and Japan) and against over 36,000
                                         surface stations worldwide shows that PARDIG consistently outperforms IMERG V07 (Final and Early),
                                         MSWEP V3, ERA5, and HRES across precipitation thresholds and regions, with the largest improvements
                                         at extreme intensities. Case studies of extreme precipitation events demonstrate that PARDIG successfully
                                         captures their spatial structure and timing. The improvements also extend to forecasting: WeatherNext 3,
                                         a global weather model, produces more skillful precipitation forecasts when trained to predict PARDIG.
                                         Both the historical and near-real-time PARDIG datasets are openly available under a CC BY 4.0 license.


                                         1. Introduction
                                         Precipitation plays a central role in the Earth system, with far-reaching ecological and societal
                                         impacts. It serves as a primary driver for hydrological modeling, agricultural planning, and hazard
                                         management. Reliable observation records are therefore essential, yet the episodic and spatially
                                         heterogeneous nature of precipitation makes continuous monitoring across the globe exceptionally
                                         challenging. Rain gauges provide high-quality observations but are sparse and unequally distributed.
                                         A recent study found that only 13.4% of the global land surface meets the World Meteorological
                                         Organization’s requirements for annual precipitation monitoring, with severe gaps across oceans,
                                         developing regions, and high latitudes (Su et al., 2026). Further, many rain gauges measure only
                                         daily accumulations, omitting important information about the diurnal cycle and sub-daily extremes.
                                         Ground-based weather radars provide yet another popular source of precipitation data: their active
                                         sensing delivers high-resolution, low-latency observations for a wide range of applications. However,
                                         radars are expensive to set up and maintain, leaving dense, continuous network coverage largely
                                         confined to a handful of developed regions and absent over oceans (Saltikoff et al., 2019). These gaps
                                         and uncertainties in precipitation observations are widely recognized as a major bottleneck limiting
                                         streamflow simulation and flood prediction accuracy (Kavetski et al., 2006; Beck et al., 2017; Kratzert
                                         et al., 2021). More broadly, closing these coverage gaps is essential for disaster risk reduction, climate
                                         adaptation, and the improvement of weather forecast generation and validation.



                                         Corresponding author(s): {guysha, srasp, alvarosg}@google.com
                                         © 2026 Google DeepMind. All rights reserved

## Page 2

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



   The community has developed a rich landscape of global precipitation products to address these
gaps, broadly falling into four categories.
Gauge-only products such as GPCC (Schneider et al., 2014) and CPC Unified (Chen et al., 2008)
interpolate station records onto global land grids, offering high accuracy where gauges are dense but
inheriting the spatial gaps, ocean absence, and daily resolution of the underlying networks.
Satellite-based products use passive spaceborne observations from geostationary satellites or low-
Earth orbiting microwave radiometers to build global, or near-global, precipitation estimates. The
most prominent among those is IMERG (Huffman et al., 2020, 2023) but many others exist (Hsu et al.,
1997; Joyce et al., 2004; Aonashi et al., 2009; Nguyen et al., 2020). While widely used, traditional
operational products often struggle to match ground-based observations: methods that primarily
rely on passive microwave retrievals like IMERG, for example, require morphing and interpolation
algorithms to fill gaps between satellite overpasses, which can smooth fine-scale structure and degrade
sub-daily performance (Li et al., 2023; Wang and Tian, 2025). More recently, deep learning approaches
have shown promising improvements by training models to map satellite observations directly to
regional ground radar (Cannon et al., 2026) or, as in Oya (Brempong et al., 2025), to spaceborne
GPM retrievals; however, these models operate on local spatial patches and rely solely on satellite
observations, without incorporating the three-dimensional atmospheric state.
Reanalysis products such as ERA5 (Hersbach et al., 2020) and JRA-55 (Kobayashi et al., 2015)
provide globally complete fields by assimilating observations into physical atmospheric models, but
their precipitation remains a diagnostic byproduct of convective and microphysical parameterization
schemes. As a result, model-based precipitation suffers from persistent, well-documented biases,
including systematic overestimation of light rain frequency, underestimation of heavy precipitation
intensity, and premature triggering of the diurnal convective cycle (Stephens et al., 2010; Lavers
et al., 2022; Wang and Tian, 2025; Bechtold et al., 2014).
Merged multi-source products such as MSWEP (Beck et al., 2019b; Wang et al., 2026) and GMCP
(Ma et al., 2025) push skill further by combining satellite, reanalysis, and gauge data. However,
existing merged products post-process intermediate precipitation estimates rather than learning
directly from the underlying multi-spectral imagery and three-dimensional atmospheric state, thereby
inheriting limitations of their inputs. Furthermore, while gauge correction improves accuracy where
station networks are dense, it introduces reporting latency, offers limited benefit over oceans and
sparsely gauged regions, and complicates independent verification where radar composites cover the
same densely gauged regions.
    Meanwhile, advances in graph neural networks and transformer architectures have revolutionized
weather forecasting (Bi et al., 2023; Lam et al., 2023; Lang et al., 2024; Price et al., 2025; Alet et al.,
2025). Building on this foundation, WeatherNext 3 (Rasp et al., 2026) showed that a spherical graph-
mesh transformer can take both atmospheric state analyses and direct, non-analysis observational
streams as inputs, and also learn directly from observational targets. However, these advances
have been directed toward forward weather forecasting, and have not yet been applied to global
precipitation estimation.
   In this paper, we introduce PARDIG (Precipitation AI Reanalysis: Densely Inferred GPM), a
novel approach to global precipitation estimation. PARDIG trains a graph-mesh transformer neural
network to predict sparse measurements from the active spaceborne radar onboard the Global
Precipitation Measurement (GPM) core observatory, given multi-modal input observations. Our
approach leverages two complementary properties: first, GPM provides sparse but high-quality
precipitation measurements along its orbital swaths that can serve directly as supervision; second,
multi-spectral geostationary satellite imagery and 3D atmospheric state analyses provide globally


                                                                                                         2

## Page 3

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



dense, complementary signatures of precipitation. By training a neural network to map these dense
multi-modal inputs to the sparse radar targets, PARDIG learns this relationship and applies it densely
across the globe at every timestep to produce a complete precipitation field. Crucially, by relying
exclusively on spaceborne GPM retrievals for supervision and calibration, PARDIG never uses ground-
based radar or rain gauge observations at any stage, decoupling global skill from local gauge density
and keeping all ground-based networks strictly independent for evaluation.
    We produce two complementary datasets: our primary product, PARDIG-NRT (Near-Real-Time),
combines ECMWF HRES atmospheric state and surface fields with a 30-minute, 11-channel geostation-
ary satellite mosaic to produce global precipitation estimates at 0.1◦ spatial and 15-minute temporal
resolution (2016–present), delivered operationally with an end-to-end latency of 2–8 hours from
observation time; and a historical variant, PARDIG-LR (Long Record), which uses ERA5, GridSat-B1
(Knapp et al., 2011), and passive microwave sounders to extend coverage back to 1999, demonstrat-
ing that learning from sparse radar targets is a general paradigm that readily transfers across input
streams.
    Through comprehensive evaluation against three independent radar networks spanning three
continents (MRMS over the US, EURADCLIM over Europe, and JMA Radar-AMeDAS over Japan),
over 36,000 surface stations worldwide, and multiple extreme precipitation events, we demonstrate
that PARDIG consistently outperforms IMERG V07 (Final and Early), MSWEP V3, ERA5, and HRES
across precipitation thresholds and regions. The largest improvements occur at extreme intensities
where existing products struggle most. Furthermore, the benefits extend downstream: using PARDIG
as a training target in WeatherNext 3 leads to measurably improved precipitation forecasts compared
to training on IMERG Final or analysis precipitation.


2. Model and Training Data

2.1. Input Data

PARDIG ingests multi-modal observations through two primary data streams, atmospheric analysis
and geostationary satellite imagery (Figure 1). For each reference time 𝑡0 , the temporal input window
spans the 4-hour half-open interval [ 𝑡0 − 2 h, 𝑡0 + 2 h), comprising four hourly atmospheric state
snapshots (𝑡0 − 2 h, 𝑡0 − 1 h, 𝑡0 , and 𝑡0 + 1 h) and eight 30-minute geostationary frames (𝑡0 − 120 min
to 𝑡0 + 90 min).


Atmospheric state fields. ECMWF’s operational High-Resolution Forecast (HRES) short-range
forecasts (lead times 0–5 h from each 6-hourly cycle, forming a continuous hourly stream from
2016) provide upper-air variables (temperature, geopotential, winds, humidity, vertical velocity)
at 13 pressure levels, plus surface fields (Table A.2.1). We use the pressure level variables at 0.25◦
resolution and the surface variables at both 0.1◦ and 0.25◦ .


Geostationary satellite imagery (SatWeave). PARDIG-NRT ingests SatWeave,1 a global composite
mosaic of operational geostationary satellites (GOES, Meteosat, and Himawari) released concurrently
with the PARDIG datasets and previously used in Agrawal et al. (2025) and WeatherNext 3 (Rasp
et al., 2026). Out of the 17 spectral channels in the publicly released SatWeave dataset, PARDIG-NRT
ingests 11 channels (spanning visible, near-infrared, shortwave infrared, water vapor, and thermal
infrared bands; Table A.2.1) at a 30-minute cadence from 2016 onward, regridded to both 0.1◦ and
0.25◦ resolution.
  1 https://developers.google.com/weathernext/guides/satweave




                                                                                                        3

## Page 4

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



   The input streams detailed above correspond to our primary near-real-time product (PARDIG-
NRT). For the historical variant (PARDIG-LR, extending back to 1999 prior to SatWeave availability),
HRES is replaced with ERA5, SatWeave with standalone NOAA GridSat-B1, and polar-orbiting passive
microwave sounder radiances are incorporated, with all inputs introduced at 0.25◦ resolution. More
details can be found in Appendices A.1 and A.2.


2.2. Training Target: Sparse GPM Data

PARDIG is trained to predict observations from the GPM (Global Precipitation Measurement) Core
Observatory satellite (Hou et al., 2014) over 2016–2023 (for PARDIG-NRT). The target variable is
the near-surface precipitation rate from GPM’s Combined Radar-Radiometer Algorithm (CORRA),
which merges the Dual-frequency Precipitation Radar (DPR) and the GPM Microwave Imager (GMI)
to produce calibrated precipitation profiles (Grecu et al., 2016). The temporal output (or target)
window spans ±1 hours centered on the target time 𝑡0 , totalling 2 consecutive hours of sparse GPM
data (∼500,000 footprints per window, or ∼250,000 per hour).
    GPM observations are sparse in both space and time. The raw CORRA product is not a map but
a set of individual radar footprints, each resolving a ground patch of ∼5 km across and carrying a
latitude, a longitude, an observation time, and a single near-surface precipitation rate; successive
scans sweep out a swath ∼245 km wide along the satellite’s 65◦ -inclination orbit, providing coverage
out to ∼67◦ N/S (Iguchi et al., 2024). These footprints supervise the model at their native positions and
times, and are never gridded or interpolated onto a regular map. Because the Core Observatory revisits
a given location only once every few days, any individual location is unobserved the overwhelming
majority of the time.


2.3. Architecture

PARDIG adopts the core graph-mesh transformer and continuous coordinate-query architecture of
WeatherNext 3 (Rasp et al., 2026), adapting a single step of the model from autoregressive ensemble
forecasting to single-pass probabilistic precipitation retrieval (Figure 1). Whereas WeatherNext 3
generates ensemble trajectories by rolling the atmospheric state forward in time with injected noise to
forecast full atmospheric fields alongside multiple gridded and sparse observational targets, PARDIG
runs a single noise-free forward pass over [ 𝑡0 −2 h, 𝑡0 +2 h) and retains only the continuous coordinate-
query output head (used for surface weather stations in WeatherNext 3), supervised here on sparse
GPM CORRA footprints to predict discretized marginal precipitation distributions directly. As in
WeatherNext 3, the dense multi-modal input grids are encoded onto a global icosahedral mesh (40,962
nodes, 6 refinement levels), processed through sparse transformer attention, using a smaller capacity
of 16 layers and latent dimension 512 (versus 32 layers and dimension 1024 in WeatherNext 3) with
no dropout, and decoded back onto a dense latitude-longitude latent grid where features are refined
by a shallow convolutional network. Processing the full sphere on the mesh provides a large spatial
receptive field that captures synoptic-scale context while producing seamless global fields without
the patch-boundary artifacts of regional or tiled models. For PARDIG-NRT, a dedicated 0.1◦ grid
encoder-decoder stream processes the higher-resolution surface and geostationary inputs alongside
the 0.25◦ stream to preserve fine-scale convective structure on the latent grid.
    The key mechanism enabling PARDIG to learn from sparse orbital swaths and generalize to dense
global maps is a coordinate-query output head that operates on top of this dense latent grid. Given
any spatio-temporal query coordinate (lat, lon, Δ𝑡 ), where Δ𝑡 = 𝑡 − 𝑡0 is the time offset relative to
the window center, the output head bilinearly interpolates the latent grid to (lat, lon), combines the
interpolated features with an embedding of Δ𝑡 , and passes the result through a shared multilayer


                                                                                                        4

## Page 5

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure 1 | Model overview. Schematic showing the different input and output modalities, temporal
offsets, and training and inference pathways of PARDIG. For each reference time 𝑡0 (marked 𝑇 = 0 on
the timeline), PARDIG takes two sources of input spanning a 4-hour half-open window ([−2 h, +2 h)):
four hourly atmospheric analysis frames (−2 h to +1 h), and eight geostationary satellite mosaic
frames at 30-minute cadence (−120 min to +90 min). Upper-air atmospheric fields are ingested
at 0.25◦ resolution, while surface fields and the geostationary mosaic are provided at both 0.1◦
and 0.25◦ resolution. PARDIG’s output head predicts binned precipitation probabilities at arbitrary
spatial and temporal resolution (i.e., is continuously queryable in space and time). During training
(blue), the model is queried at off-grid, sparse GPM CORRA radar swath data within a ±60-minute
window around 𝑡0 . At inference (green), the model is queried on a global 0.1◦ grid at four 15-minute
timesteps (−15, 0, +15, and +30 minutes), and the predicted probability histograms are converted
via Quantitative Precipitation Estimation (QPE) into deterministic precipitation rate fields.


perceptron (MLP) to predict a binned precipitation probability distribution. Because the encoder and
processor always construct a complete global latent grid from the dense inputs, the output head can
be queried at arbitrary locations and times within the target window. During training, we query the
head only at the known positions and timestamps of the sparse GPM CORRA footprints. At inference,
we run one pass per hour 𝑡0 and query the same head at every point on a global 0.1◦ grid across

                                                                                                       5

## Page 6

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



four sub-hourly offsets (Δ𝑡 ∈ {−15, 0, +15, +30} minutes), producing a complete global precipitation
field every 15 minutes. Because the output head is queried at continuous coordinates, this 0.1◦ ,
15-minute output grid is a design choice rather than an architectural limitation, and the model can be
queried at finer spatial or temporal resolution if desired. Aside from these adaptations, the underlying
encoder, mesh processor, and decoder blocks follow the design of WeatherNext 3; full architectural
specifications and training details are provided in Appendix A.4.


2.4. Probabilistic Output and Quantitative Precipitation Estimation

Rather than predicting a single deterministic precipitation rate, PARDIG outputs a probability distribu-
tion over precipitation intensity through a binned classification approach, following the methodology
introduced by MetNet (Sønderby et al., 2020). For each query coordinate, the model predicts logits
over 14 precipitation rate bins defined by 15 boundaries (in mm/h). Bin probabilities are computed
via softmax, and the training loss is cross-entropy against the discretized GPM observation. This
classification formulation avoids a well-known limitation of regression losses (MSE, MAE): for skewed
distributions like precipitation, regression produces conditional-mean predictions that systematically
overestimate light rain frequency and underestimate heavy precipitation intensity (Ravuri et al., 2021;
Andrychowicz et al., 2023).
    While the resulting per-bin probabilities provide a marginal probability distribution at each query
point that can directly support probabilistic applications in future work, in this paper we focus on
deriving deterministic precipitation rates from the predicted distribution. To do so, we first compute
the exceedance probability 𝐸 𝑘 = 𝑃 (precip ≥ 𝑏𝑘 ) for each bin boundary 𝑏𝑘 by summing the probabilities
of all bins at or above 𝑏𝑘 . Using a fixed threshold of 𝐸 𝑘 ≥ 0.5 across all bins would correspond to
extracting the median of the predicted distribution; however, because precipitation distributions are
skewed toward dry and light-rain bins, the median systematically underestimates rain occurrence and
heavy intensities. Similar to Andrychowicz et al. (2023), we instead apply rate-dependent probability
thresholds {𝜏𝑘 } (Table A.3.1), chosen so that the resulting precipitation rate frequencies approximately
match the empirical GPM CORRA distribution. Given the highest bin boundary 𝑏𝑘∗ for which 𝐸 𝑘∗ ≥ 𝜏𝑘∗ ,
we obtain the final deterministic estimate by linearly interpolating between 𝑏𝑘∗ and 𝑏𝑘∗ +1 according
to how far 𝐸 𝑘∗ exceeds 𝜏𝑘∗ relative to the remaining gap 𝜏𝑘∗ +1 − 𝐸 𝑘∗ +1 (or assigning 0 mm/h if no
threshold is exceeded), producing smooth rate estimates rather than discrete bin assignments. Full
mathematical details and the chosen probability thresholds are provided in Appendix A.3.


3. Evaluation Setup

3.1. Evaluation Ground Truths

We evaluate PARDIG against four independent ground truth sources spanning different continents
and observation types, none of which are used to train or calibrate PARDIG. We focus the main text on
hourly accumulations, the finest temporal resolution common to all ground-truth datasets and baseline
products, while evaluations of native 15-minute instantaneous rates and longer accumulations are
presented in Appendices A.12 and A.13. For all evaluations, we bilinearly interpolate the precipitation
estimates in space (with no temporal interpolation) to the ground-truth data.


Radar networks. Three regional radar composites serve as gridded ground truth in Figures 2
and 4. Over the contiguous United States we use the MRMS (Multi-Radar Multi-Sensor) Quantitative
Precipitation Estimate Pass-2 product, which merges ∼180 radars with gauge data (Zhang et al., 2016).
Over Europe we use EURADCLIM (European Radar Climatology), a gauge-adjusted, retrospectively


                                                                                                        6

## Page 7

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



reprocessed dataset built by KNMI from OPERA composites (Overeem et al., 2023). At the time
of evaluation, EURADCLIM was only available until the end of 2023. Over Japan we use JMA
Radar-AMeDAS, which merges C-band radar with the AMeDAS gauge network (Makihara, 1996).
Evaluations against all three radar composites span 2016–2023 in the main text, with MRMS and
JMA Radar-AMeDAS extended through 2025 in the year-by-year evaluation (Appendix A.14.1).


Surface weather stations (rain gauges). We use 36,678 quality-controlled surface stations report-
ing hourly rain-gauge measurements from Synoptic’s2 derived precipitation service over 2018–2023.
To ensure reliable per-station skill estimates and exclude short-lived stations or event-only gauges
(which transmit only when precipitation occurs and omit dry hours), we require stations to have at
least 750 valid hourly measurements (> 1 month) with at least 50 positive (≥ 1 mm/h) and at least
50 negative (< 1 mm/h) observations and at most 50% positive hours, alongside basic coordinate and
duplicate-feed quality control detailed in Appendix A.6.
   The two observation types have complementary strengths and limitations. Radar composites
provide spatially continuous pixel averages, but they infer precipitation indirectly from reflectivity
and are only available for small parts of the globe. Station gauges measure accumulation directly
and cover many regions, albeit unevenly, but provide only point measurements, introducing a spatial
representativeness mismatch against kilometer-scale satellite and model estimates.
   In addition to these independent radar and station benchmarks, in the appendix we evaluate
PARDIG against GPM CORRA observations stratified by year (Appendix A.14) and by region (Ap-
pendix A.15), to assess temporal generalization across training and held-out periods and spatial
consistency beyond the radar- and station-covered areas.


3.2. Baseline Products

We benchmark PARDIG against five reanalysis and operational products. Comprehensive multi-product
evaluations generally rank NASA’s IMERG among the best satellite-based products, compared with
alternatives such as GSMaP, CMORPH, PERSIANN, and PDIR-Now (Beck et al., 2019a; Xu et al., 2022;
Wang and Tian, 2025). IMERG Final V07, MSWEP V3, and ERA5 represent leading retrospective
satellite, multi-source merged, and reanalysis benchmarks, respectively, while IMERG Early V07 and
HRES serve as operational near-real-time counterparts.


IMERG. NASA’s IMERG provides global precipitation estimates based on data from the GPM satel-
lite constellation, in particular combining low-Earth orbit passive microwave radiometer data and
geostationary infrared imagery. IMERG is available at 30 minute temporal and 0.1◦ spatial resolution
going back to 1998. IMERG is available in an Early, Late and Final version. Here we evaluate the
low-latency Early version, available with a ∼4-hour latency, and the highest-quality Final version,
which is released with a delay of ∼3.5 months and applies a monthly bias adjustment over land using
the gridded GPCC rain-gauge analysis (Schneider et al., 2014). We omit the intermediate Late version
for simplicity, as its performance is bounded by the Early and Final versions. At the time of writing
the most current IMERG version was V07. An update to V08 is currently in development3 .


ERA5. ECMWF’s ERA5 (Hersbach et al., 2020) is the most commonly used global atmospheric
reanalysis, providing hourly three-dimensional state estimates of the atmosphere going back to 1940
  2 https://synopticdata.com/
  3 https://gpm.nasa.gov/data/news/update-imerg-v08-transition-schedule-aug-2026




                                                                                                       7

## Page 8

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



at 0.25◦ . ERA5 is produced by assimilating a wide range of observations into a numerical weather
prediction model. Crucially, precipitation is largely not directly assimilated but rather is indirectly
predicted by the model physics. Final quality-checked ERA5 fields are released after 2–3 months,
while a preliminary low-latency stream (ERA5T) is available with a delay of roughly 5 days.


HRES. As a low-latency analysis-based precipitation estimate we evaluate short-range forecasts
from ECMWF’s operational high-resolution forecast model at 0.1◦ . Specifically we evaluate the first 6
hours of every 6-hourly forecast cycle. When compared to ERA5, HRES has the advantage of higher
spatial resolution, and benefits from advancements in model physics achieved in the past decade, but
the disadvantage of an earlier observation cutoff.


MSWEP. GloH2O’s Multi-Source Weighted-Ensemble Precipitation V3 (Wang et al., 2026) provides
global hourly precipitation estimates at 0.1◦ resolution from 1979 onward by blending satellite
retrievals, ERA5 reanalysis, and rain-gauge observations using machine learning. MSWEP V3 offers
both a retrospective gauge-corrected archive (MSWEP-GC) and a near-real-time stream (MSWEP-NRT).
Here we evaluate MSWEP-GC, as it represents MSWEP’s highest-accuracy version and archived MSWEP-
NRT retains only finalized (∼5-day) fields rather than initial real-time estimates. Unlike satellite-only
or NWP products, MSWEP-GC directly incorporates daily rain-gauge observations and trains its
blending model on regional gauge and radar references (including Stage-IV and EURADCLIM).


3.3. Evaluation Protocol and Metrics

Evaluating precipitation datasets over multi-year records against independent observation networks
is standard practice to adequately sample interannual variability and extreme events (Beck et al.,
2019a; Xu et al., 2022). Our multi-year radar evaluations span 2016–2023 (and the global station
evaluations span 2018–2023), which represent the common overlap periods over which all evaluated
products (including PARDIG-LR, which ends in 2023) and the respective ground-truth records (in
particular, EURADCLIM, which ends in December 2023) are simultaneously available.
    Although these multi-year windows overlap with the PARDIG-NRT training period (2016–2023),
the ground-based benchmarks remain out-of-sample in two respects. First, all ground-based evalua-
tions are strictly cross-modal: PARDIG is supervised exclusively by spaceborne GPM CORRA retrievals
and never uses ground radar or rain gauge observations at any stage. Second, while evaluating
directly against GPM footprints during 2016–2023 is in-sample, ground-based networks are not:
GPM’s narrow orbital swath (∼245 km width with revisit times of several days) samples only a few
percent of hourly grid-cell observations, so the vast majority of the space-time points evaluated in the
radar and station records had no GPM overpass. In addition, to verify temporal generalization directly,
we evaluate PARDIG-NRT across the strictly held-out post-training years 2024–2025 (Appendix A.14),
both against GPM CORRA swaths (Figure A.14.2) and against the radar networks that extend beyond
2023 (MRMS over CONUS and JMA Radar-AMeDAS over Japan; Figure A.14.1). Whereas GPM
evaluations show the expected modest difference between in-training (2016–2023) and unseen
(2024–2025) satellite swaths, the independent radar evaluations exhibit no degradation between
2016–2023 and 2024–2025 across any region or threshold, confirming consistent generalization to
future years and an operational near-real-time setting.
    We evaluate all products using the Critical Success Index (CSI = hits / (hits + misses + false
alarms)), which penalizes both missed precipitation and false alarms without rewarding correct
negatives, an essential property given that most grid cells are dry at any given time. A suite of
additional categorical metrics (F1 score, precision, recall, SEDI, frequency bias, and FSS) is provided


                                                                                                        8

## Page 9

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



in Appendix A.10.


4. Results

4.1. Multi-Regional Radar Evaluation




Figure 2 | Precipitation detection skill across rain rate thresholds. CSI as a function of hourly
precipitation rate threshold evaluated against three independent, gauge-adjusted ground radar
networks (multi-year means): (a) MRMS over the contiguous United States (CONUS, 2016–2023),
(b) EURADCLIM over Europe (2016–2023), and (c) JMA Radar-AMeDAS over Japan (2016–2023).
PARDIG-NRT (solid blue) consistently achieves the highest CSI across all rain rate thresholds in all
three regions, with the largest relative improvements over the baselines occurring at higher rain rates.
Numerical CSI values are provided in Table A.10.1; see Figure A.14.1 for year-by-year stability and
Appendix A.10 for additional categorical metrics.

    PARDIG achieves the highest CSI at every threshold in all three evaluation regions, with consistent
improvements across all precipitation rates (Figure 2). At the 1 mm/h threshold, PARDIG-NRT
achieves a multi-year mean CSI of 0.48 over CONUS, compared with 0.43 for MSWEP-GC, 0.38
for IMERG Final, and 0.28 for ERA5. At 4 mm/h, the gap widens: PARDIG-NRT scores 0.37, while
MSWEP-GC falls to 0.29, IMERG Final to 0.26, and ERA5 to 0.10. At 25 mm/h, baseline products
retain very limited skill (CSI ≤ 0.03), while PARDIG-NRT achieves 0.12, a considerable step change.
The pattern holds across the other two radar networks over Europe and Japan.
     Year-by-year evaluations (Figure A.14.1) show strong interannual stability across all products and
confirm that PARDIG-NRT’s skill carries over without degradation to the held-out post-training years
(2024–2025). Over CONUS, held-out CSI reaches 0.48–0.49 at 1 mm/h and 0.24–0.25 at 15 mm/h
(versus 2016–2023 means of 0.48 and 0.21), with similarly steady generalization over Japan across
all thresholds (Appendix A.14).
    The frequency bias (ratio of predicted to observed precipitation frequency, Figure A.10.1(d1–d3))
confirms that PARDIG is reasonably calibrated across thresholds. MSWEP-GC, IMERG Final, and
IMERG Early are less biased at light-to-moderate rain rates but increasingly underforecast heavy
events (≥ 15 mm/h), whereas ERA5 and HRES systematically overestimate light rain frequency and
drop sharply toward zero at higher rates, a well-known limitation of model-based precipitation;
the global precipitation distributions (Appendix A.7) further illustrate this contrast, with ERA5 and
HRES predicting precipitation over a substantially larger fraction of global area than satellite and
merged products. PARDIG achieves both higher precision and higher recall at nearly all thresholds,
highlighting that the CSI improvements come from more accurately estimating the timing and location

                                                                                                        9

## Page 10

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



of precipitation rather than simply predicting more rain or being better calibrated (Figure A.10.1(b1–
b3) and Table A.10.2).
    Additional radar evaluations at 6-hour and 24-hour accumulation timescales are provided in
Appendix A.13, confirming that strong skill extends beyond the hourly resolution to sub-daily and
daily precipitation, timescales that are also commonly used in hydrological and weather applications.


4.2. Global Station Evaluation

Figure 3 presents a global map of per-station ΔCSI (PARDIG-NRT minus IMERG Final) across 36,678
quality-controlled surface gauge stations worldwide (Section 3.1), evaluated at the 1 mm/h hourly
threshold.




Figure 3 | Global station-level skill improvement. Per-station CSI difference (ΔCSI: PARDIG-NRT
minus IMERG Final) across 36,678 independent quality-controlled Synoptic surface rain-gauge
stations worldwide (2018–2023), evaluated at the 1 mm/h hourly accumulation threshold. Blue
circles indicate stations where PARDIG-NRT achieves higher CSI; red circles indicate stations where
IMERG Final achieves higher CSI (color scale clipped to [−0.20, +0.20]). The inset histogram shows
the distribution of per-station ΔCSI values across all 36,678 stations (with the neutral center bin
| ΔCSI| < 0.01 shaded grey).

    Defining stations within the neutral center bin (| ΔCSI| < 0.01) as tied, PARDIG-NRT outperforms
IMERG Final at 89.9% of stations worldwide, whereas IMERG Final is better at 4.6% and 5.5% are
tied. Across all 36,678 stations, PARDIG-NRT achieves a mean CSI of 0.36 compared with 0.28 for
IMERG Final, a mean improvement of +0.08 CSI points (+28.5% relative). The inset histogram is
heavily right-skewed, peaking at ΔCSI = 0.10, with over one-third of all stations (35.9%) exhibiting a
gain of ΔCSI ≥ +0.10.
   The improvement spans all continents with observing stations. Although gauge coverage in the

                                                                                                       10

## Page 11

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



tropical and subtropical belt (30◦ S–30◦ N) is sparser than in the Northern Hemisphere mid-latitudes,
across the 2,841 stations in this band PARDIG-NRT outperforms IMERG Final at 96.8% of stations (vs.
0.8% for IMERG Final and 2.5% tied), with a mean gain of +0.12 CSI points (0.36 vs. 0.24, +52%
relative), compared with 89.3% of stations and a mean gain of +0.08 CSI points (0.36 vs. 0.28, +27%
relative) poleward of 30◦ . Conversely, the small fraction of stations where IMERG Final scores higher
(4.6% globally) occurs primarily in high-elevation mountainous terrain at mid-latitudes, such as parts
of the North American Rockies and the European Alps.
   A similar per-station comparison between PARDIG-NRT and MSWEP-GC, along with station-
averaged CSI across all hourly thresholds (0.2–25 mm/h) for all seven products (including PARDIG-
LR), is provided in Appendix A.10.7. Finally, to complement these station evaluations in regions
where ground-based networks are sparse or absent, we also evaluate PARDIG-NRT against held-out
GPM CORRA swaths across 16 regional domains (Appendix A.15), confirming strong skill over tropical
and southern-hemisphere landmasses.


4.3. Extreme Precipitation Case Studies

To illustrate how these multi-year statistical results manifest at the storm scale, Figure 4 examines one
recent high-impact precipitation event from each of our three radar benchmark regions, chosen to
span three distinct dynamical regimes and accumulation windows: convective flash floods in central
Texas (Kerr County, July 2025, 1h), frontal and orographic floods in Slovenia (August 2023, 3h), and
tropical cyclone landfall in Japan (Typhoon Shanshan, August 2024, 6h). The Texas and Japan events
occurred after the 2016–2023 training period, and the Slovenia event occurred in the final year of
EURADCLIM availability. For each event, we show 8 sequential time steps comparing gauge-adjusted
radar ground truth, PARDIG-NRT, and IMERG Final.


Kerr County flash floods, Texas (Figure 4(a), July 2025, 1h accumulation). An intense mesoscale
convective system produced localized extreme precipitation over central Texas. At the 1-hour accu-
mulation window, PARDIG resolves individual convective cells rather than smoothing them into a
broad, diffuse precipitation field, capturing the rapid onset and movement of the system with high
fidelity against MRMS radar. The advantage over IMERG is most pronounced at extreme thresholds:
at 15 mm/h and 25 mm/h, PARDIG achieves event-level CSIs of 0.29 and 0.10, compared to 0.08 and
0.02 for IMERG Final.


Slovenia floods (Figure 4(b), August 2023, 3h accumulation). A slow-moving frontal system
produced sustained heavy precipitation over the Julian Alps and surrounding valleys, triggering the
most extreme flood event in Slovenia in recent decades (Bezak et al., 2023). PARDIG accurately
captures the spatial structure, location, and progression of the precipitation bands observed in the
EURADCLIM radar composite, though it overestimates precipitation intensity during the final three
frames as the system shifts southward. Despite this late-stage intensity bias, PARDIG outperforms
IMERG Final across all thresholds over the event, achieving a CSI of 0.38 versus 0.32 at a 4 mm/h
mean rate (12 mm/3h) and 0.22 versus 0.16 at 7 mm/h (21 mm/3h).


Typhoon Shanshan (Figure 4(c), August 2024, 6h accumulation). Typhoon Shanshan made
landfall in southwestern Japan with extreme rainfall. PARDIG reproduces the asymmetric precipitation
distribution characteristic of tropical cyclones (heavy rainfall concentrated in the northeast quadrant
relative to the storm center) as well as the feeder bands extending hundreds of kilometers from the
core. Over the 48-hour cyclone passage, PARDIG achieves slightly higher skill than IMERG Final


                                                                                                        11

## Page 12

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure 4 | High-resolution case studies of extreme precipitation events. Sequential 8-step pro-
gressions for (a) Kerr County convective flash floods, Texas (July 2025, 1h mean rate, MRMS), (b)
Orographic floods, Slovenia (August 2023, 3h mean rate, EURADCLIM), and (c) Typhoon Shanshan
landfall, Japan (August 2024, 6h mean rate, JMA Radar-AMeDAS). Rows display gauge-adjusted
radar ground truth (top, bold frame), PARDIG-NRT (middle), and IMERG Final V07 (bottom) in
mm/h, each shown at its native spatial resolution (0.01◦ for MRMS and JMA Radar-AMeDAS, 0.02◦
for EURADCLIM, and 0.1◦ for PARDIG-NRT and IMERG Final). Column headers denote accumulation
interval start times in UTC ([ 𝑡, 𝑡 + Δ𝑡 )); light grey shading in the ground-truth panels indicates regions
outside radar coverage. Numerical CSI verification across thresholds is detailed in Table A.10.3.


                                                                                                         12

## Page 13

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



across all thresholds, with an event CSI of 0.46 versus 0.43 at 24 mm/6h (4 mm/h mean rate) and
0.38 versus 0.36 at 42 mm/6h (7 mm/h mean rate).
    Two additional case studies from 2017 and 2023 that also include PARDIG-LR and MSWEP-GC
are shown in Figure A.10.2. Although a handful of storms cannot by themselves establish general
performance, the sharper rainband structure and heavy-rain skill seen across these examples align
with the multi-year radar and gauge evaluations in Sections 4.1 and 4.2 and Appendix A.13.


4.4. Spatiotemporal Structure and Physical Consistency

Beyond grid-point categorical skill, PARDIG preserves fine-scale spatial structure and sub-hourly
temporal evolution without over-smoothing precipitation fields in space or time. Globally, PARDIG
retains higher spherical harmonic variance across 50–200 km wavelengths than MSWEP-GC, IMERG
Final, or HRES (Appendix A.11.1), and CONUS spatial semivariograms against MRMS radar confirm
that this variance reflects a more realistic spatial correlation decay (240–250 km decorrelation length
vs. 150–170 km for MRMS, 290–300 km for HRES and IMERG Final, and 330 km for MSWEP-GC;
Appendix A.11.2). At its native 15-minute cadence, PARDIG-NRT maintains uniform skill across all
intra-hour offsets and exhibits rapid frame-to-frame decorrelation approaching MRMS instantaneous
radar, avoiding the slower decorrelation of morphed satellite retrievals (Appendix A.12).
    Across regional and latitudinal climatologies, PARDIG reproduces observed diurnal and seasonal
regimes (Appendix A.8), capturing the nocturnal convective peak over the US Great Plains and
matching JMA radar over Kyushu, while overestimating seasonal cycle amplitude over the European
Alps (underestimating wintertime relative to summertime precipitation). Across tropical regions
without ground radar (South America, Central Africa, and South Asia), PARDIG agrees closely with
IMERG Final in seasonal cycle and peaks between ERA5 (which triggers convection too early) and
IMERG Final in diurnal phase. Globally, its zonal-mean profile closely tracks IMERG Final across
the Intertropical Convergence Zone, subtropical dry zones, and mid-latitude storm tracks, while
estimating lower mean rates toward the poles (Appendix A.9).
    Finally, PARDIG-NRT and the historical PARDIG-LR variant remain closely aligned across their
2016–2023 overlap, exhibiting near-identical global precipitation distributions with area-weighted
global means within 2% and aligned upper tails through 𝑝99.999 (Appendix A.7.1). Extending further
back in time, PARDIG-LR maintains stable annual means from 2008 through 2023, whereas sparser
early-2000s satellite observations induce a distributional shift prior to 2008, evidenced by lower annual
mean rates (Appendix A.7.2). Across the independent radar and station benchmarks, PARDIG-LR
closely tracks PARDIG-NRT, outperforming all external baselines at 1-hour and 6-hour accumulations,
while MSWEP-GC is comparable or slightly better in some of the 24-hour evaluations (Appendices A.10,
A.10.7 and A.13).


4.5. Improving Precipitation Forecasts

PARDIG has already been used to improve precipitation forecasts in the recently released WeatherNext
3 (WN3) model (Rasp et al., 2026). WN3 is a state-of-the-art global, probabilistic, medium-range
forecast model with two precipitation specific output heads, one trained against IMERG Final data and
one against PARDIG. The PARDIG head consistently achieves better skill when evaluated against inde-
pendent radar observations. This holds across precipitation intensities and temporal accumulations.
As an example, at early lead times (6h), CRPS when evaluated against 6h MRMS accumulations is ap-
proximately 15% lower compared to the IMERG head and 30% lower compared to the analysis-based




                                                                                                        13

## Page 14

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



precipitation head.4


5. Discussion
We have presented PARDIG, a near-real-time global precipitation estimation system that maps multi-
modal atmospheric and satellite inputs to dense global precipitation fields by learning from sparse,
high-quality spaceborne radar observations.
    Comprehensive evaluation across three independent radar networks on three continents demon-
strates that PARDIG consistently outperforms IMERG V07 (Final and Early), MSWEP-GC, ERA5,
and HRES across all precipitation thresholds, with the largest improvements at extreme intensities
(Figure 2). This advantage is confirmed across over 36,000 independent surface stations worldwide
(Figure 3) and through high-resolution case studies of extreme convective, frontal, and cyclonic events
(Figure 4). Furthermore, these improvements translate into measurably more skillful precipitation
forecasts when used to train the WeatherNext 3 global weather model (Section 4.5).
    Notably, PARDIG achieves these gains over monthly gauge-adjusted IMERG Final and gauge-
corrected MSWEP without relying on rain gauge inputs or gauge-based bias correction. Because the
satellite and reanalysis inputs are globally continuous and GPM samples precipitation along its orbital
swaths without preferential geographic coverage over land or ocean, model skill is not tied to local
ground infrastructure. While our evaluations are necessarily limited to regions with independent radar
and station observations, this spatial uniformity gives reason to expect more reliable generalization
to sparsely gauged land regions and oceans than for gauge-adjusted products or models trained on
gauge-dependent targets.
    The companion PARDIG-LR dataset extends global coverage back to 1999, demonstrating that
the sparse-to-dense architecture functions as a general framework adaptable to coarser historical
reanalysis, geostationary, and passive microwave streams. Because PARDIG-LR maintains high skill,
stable annual means from 2008 onward, and closely aligned global distributions with PARDIG-NRT
across their overlap period, the two records can be concatenated into a consistent series from 2008 to
the present; prior to 2008, however, sparser early-2000s satellite observations induce a distributional
shift in PARDIG-LR, warranting caution when using these earlier years (Appendix A.7.2).
    Several limitations of the current system warrant consideration. First, although PARDIG out-
performs baseline products overall across Europe and North America, it shows smaller margins or
occasional station-level deficits relative to IMERG Final at some high-elevation mountainous sites
(Figure 3) and underestimates wintertime relative to summertime precipitation over the European
Alps (Appendix A.8). While the causes of these localized differences are not fully understood (and
likely reflect in part the general difficulty of resolving complex orographic precipitation in atmospheric
analyses and satellite retrievals), one plausible contributing factor to explore in future work is the
GPM training target itself, as GPM’s DPR has documented sensitivity limitations for light snowfall and
drizzle (Hamada and Takayabu, 2016; Chase et al., 2022). Second, because GPM’s orbital coverage
ends at ∼67◦ N/S, estimates at polar latitudes rely on unconstrained extrapolation from the dense
inputs and should be treated with caution (Appendix A.9).
    Looking ahead, this framework can naturally incorporate additional or higher-resolution observa-
tional streams and richer training targets to further improve retrieval skill, particularly in challenging
regimes such as cold-season precipitation. More broadly, the same sparse-to-dense learning paradigm,
using continuous multi-modal context to densely infer sparse, high-precision measurements, offers a
   4 The WeatherNext 3 training used a slightly earlier internal version of PARDIG with a closely similar architecture and

input configuration.


                                                                                                                       14

## Page 15

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



general approach for other sparsely observed Earth system variables.
   Both the PARDIG-NRT and PARDIG-LR datasets are openly released, with the PARDIG-NRT archive
continuously updated to support near-real-time operational workflows and research applications.


Data Availability
PARDIG precipitation estimates at 0.1◦ spatial resolution are openly available under a CC BY 4.0
license on Google Cloud Storage as Zarr datasets at gs://pardig_1/NRT/ (PARDIG-NRT historical
archive and continuously updated near-real-time stream) and gs://pardig_1/LR/ (PARDIG-LR
historical archive, 1999–2023), with dual chunking optimized for global maps and time series
analysis. The historical archives are additionally available in the Google Earth Engine Data Catalog
at https://developers.google.com/earth-engine/datasets/catalog/projects_gc
p-public-data-weathernext_assets_PARDIG_1_NRT (PARDIG-NRT) and https://develo
pers.google.com/earth-engine/datasets/catalog/projects_gcp-public-data-wea
thernext_assets_PARDIG_1_LR (PARDIG-LR). Full documentation and access instructions are
available at https://developers.google.com/weathernext/guides/pardig.
    Operational availability of the PARDIG-NRT stream is governed by the 6-hourly ECMWF HRES
forecast initialization cycles and near-real-time SatWeave composite latency, producing 15-minute
global precipitation fields at 0.1◦ resolution with end-to-end latencies of approximately 2–8 hours
from observation time to estimate availability, depending on where the observation falls within the
6-hourly HRES cycle; full pipeline details are provided in Appendix A.5.
    The evaluation ground truth and baseline datasets used in this study are available from their
respective providers: MRMS from NOAA NSSL, EURADCLIM from KNMI, JMA Radar-AMeDAS from
JMA, IMERG from NASA GES DISC, MSWEP from GloH2O (gloh2o.org/mswep), and surface weather
station observations from Synoptic Data PBC (synopticdata.com). ERA5 data are available from the
Copernicus Climate Data Store and HRES data from ECMWF.


Acknowledgments
In alphabetical order, we thank Adriana Fernandez Lara, Assaf Shmuel, Avinatan Hassidim, Chris
Kwaku-Abdullahi, Darshan Prajapati, Devaja Shah, Drew Purves, Elinor Kruse, Frederik Kratzert, Grey
Nearing, Jash Rana, Kasia Mohammed, Keita Saito, Kunal Shah, Marc Deisenroth, Martin Gauch,
Matthew Willson, Mavish Mahomed-Silva, Oren Gilon, Patrick Ebel, Piyush Ingale, Rachel Stigler,
Rahul Mahrsee, Raia Hadsell, Remi Lam, Reuven Sayag, Shail Parekh, Shreya Agrawal, Shubham
Joshi, Shubham Kumar, Stephanie Rees, Stephanie Sanchez, Sunny Mak, Tom Andersson, Yuval
Yevnin, and Zoubin Ghahramani.
   We also thank ECMWF, EUMETSAT, GloH2O, JAXA, JMA, KNMI, NASA, and NOAA for providing
invaluable datasets to the research community.


Disclaimers
Experimental Estimates: PARDIG is an automated, experimental AI system under active research.
Estimates are provided “as-is” for informational purposes and are not official severe weather warnings.
For protection of life and property, always defer to official alerts from your local emergency authorities
and national meteorological services. Use of the PARDIG datasets is subject to a Creative Commons
Attribution 4.0 International (CC BY 4.0) license (https://creativecommons.org/licenses/b

                                                                                                        15

## Page 16

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



y/4.0/).
    This document is based on ERA5 and HRES data and products of the European Centre for Medium-
Range Weather Forecasts (ECMWF). Copyright © 2026 European Centre for Medium-Range Weather
Forecasts (ECMWF). Source: https://www.ecmwf.int. This data is published under a Creative
Commons Attribution 4.0 International (CC BY 4.0) license (https://creativecommons.org/li
censes/by/4.0/). The original ECMWF data was modified by regridding and subsetting it for use
as inputs in an AI precipitation model. ECMWF does not accept any liability whatsoever for any error
or omission in the data, their availability, or for any loss or damage arising from their use.
   Based on MSWEP precipitation data, © GloH2O.


References
S. Agrawal, M. A. Hassen, E. A. Brempong, B. Babenko, F. Zyda, O. Graham, D. Li, S. Mer-
  chant, S. H. Potes, T. Russell, D. Cheresnick, A. P. Kakkirala, S. Rasp, A. Hassidim, Y. Matias,
  N. Kalchbrenner, P. Gupta, J. Hickey, and A. Bell. An operational deep learning system for
  satellite-based high-resolution global nowcasting. arXiv preprint arXiv:2510.13050, 2025. doi:
  10.48550/arXiv.2510.13050

F. Alet, I. Price, A. El-Kadi, D. Masters, S. Markou, T. R. Andersson, J. Stott, R. Lam, M. Willson,
   A. Sanchez-Gonzalez, and P. Battaglia. Skillful joint probabilistic weather forecasting from marginals.
   arXiv preprint arXiv:2506.10772, 2025. doi: 10.48550/arXiv.2506.10772

M. Andrychowicz, L. Espeholt, D. Li, S. Merchant, A. Merose, F. Zyda, S. Agrawal, and N. Kalchbrenner.
  Deep learning for day forecasts from sparse observations. arXiv preprint arXiv:2306.06079, 2023.
  doi: 10.48550/arXiv.2306.06079

K. Aonashi, J. Awaka, M. Hirose, T. Kozu, T. Kubota, G. Liu, S. Shige, S. Kida, S. Seto, N. Takahashi, and
  Y. N. Takayabu. GSMaP passive microwave precipitation retrieval algorithm: Algorithm description
   and validation. J. Meteor. Soc. Japan, 87A:119–136, 2009. doi: 10.2151/jmsj.87A.119

P. Bechtold, N. Semane, P. Lopez, J.-P. Chaboureau, A. Beljaars, and N. Bormann. Representing
   equilibrium and nonequilibrium convection in large-scale models. J. Atmos. Sci., 71(2):734–753,
   2014. doi: 10.1175/JAS-D-13-0163.1

H. E. Beck, N. Vergopolan, M. Pan, V. Levizzani, A. I. J. M. van Dijk, G. P. Weedon, L. Brocca,
  F. Pappenberger, G. J. Huffman, and E. F. Wood. Global-scale evaluation of 22 precipitation datasets
  using gauge observations and hydrological modeling. Hydrol. Earth Syst. Sci., 21(12):6201–6217,
  2017. doi: 10.5194/hess-21-6201-2017

H. E. Beck, M. Pan, T. Roy, G. P. Weedon, F. Pappenberger, A. I. J. M. van Dijk, G. J. Huffman, R. F.
  Adler, and E. F. Wood. Daily evaluation of 26 precipitation datasets using Stage-IV gauge-radar data
  for the CONUS. Hydrol. Earth Syst. Sci., 23(1):207–224, 2019a. doi: 10.5194/hess-23-207-2019

H. E. Beck, E. F. Wood, M. Pan, C. K. Fisher, D. G. Miralles, A. I. J. M. van Dijk, T. R. McVicar, and R. F.
  Adler. MSWEP V2 global 3-hourly 0.1◦ precipitation: Methodology and quantitative assessment.
  Bull. Amer. Meteor. Soc., 100(3):473–500, 2019b. doi: 10.1175/BAMS-D-17-0138.1

N. Bezak, P. Panagos, L. Liakos, and M. Mikoš. Brief communication: A first hydrological investigation
  of extreme August 2023 floods in Slovenia, Europe. Nat. Hazards Earth Syst. Sci., 23(12):3885–3893,
  2023. doi: 10.5194/nhess-23-3885-2023


                                                                                                         16

## Page 17

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



K. Bi, L. Xie, H. Zhang, X. Chen, X. Gu, and Q. Tian. Accurate medium-range global weather forecasting
  with 3D neural networks. Nature, 619(7970):533–538, 2023. doi: 10.1038/s41586-023-06185-3

R. Bonsignori. The Microwave Humidity Sounder (MHS): In-orbit performance assessment. In Sensors,
  Systems, and Next-Generation Satellites XI, volume 6744 of Proc. SPIE, page 67440A, 2007. doi:
  10.1117/12.737986

E. A. Brempong, M. A. Hassen, M. MohamedKhair, V. Dube, S. H. Potes, O. Graham, A. Brik, A. McGov-
   ern, G. J. Huffman, and J. Hickey. Oya: Deep learning for accurate global precipitation estimation.
   arXiv preprint arXiv:2511.10562, 2025. doi: 10.48550/arXiv.2511.10562

F. Cannon, S. Pfreundschuh, B. Taylor, S. J. Munchak, R. Chase, E. Nelson, J. L’Heureux, C. Owens,
   L. Conibear, S. Flampouris, and A. Chawla. Deep learning for multisatellite precipitation re-
   trievals: Impact of Tomorrow.io’s microwave sounders. J. Hydrometeor., 27(3):453–471, 2026. doi:
   10.1175/JHM-D-25-0007.1

R. E. Carbone and J. D. Tuttle. Rainfall occurrence in the U.S. warm season: The diurnal cycle. J.
  Climate, 21(16):4132–4146, 2008. doi: 10.1175/2008JCLI2275.1

R. J. Chase, S. W. Nesbitt, G. M. McFarquhar, N. B. Wood, and G. M. Heymsfield. Direct comparisons
  between GPM-DPR and CloudSat snowfall retrievals. J. Appl. Meteor. Climatol., 61(9):1257–1271,
  2022. doi: 10.1175/JAMC-D-21-0081.1

M. Chen, W. Shi, P. Xie, V. B. S. Silva, V. E. Kousky, R. W. Higgins, and J. E. Janowiak. Assessing
 objective techniques for gauge-based analyses of global daily precipitation. J. Geophys. Res. Atmos.,
 113(D4):D04110, 2008. doi: 10.1029/2007JD009132

C. Covey, P. J. Gleckler, C. Doutriaux, D. N. Williams, A. Dai, J. Fasullo, K. Trenberth, and A. Berg.
  Metrics for the diurnal cycle of precipitation: Toward routine benchmarks for climate models. J.
  Climate, 29(12):4461–4471, 2016. doi: 10.1175/JCLI-D-15-0664.1

E. Cristiano, M.-C. ten Veldhuis, and N. van de Giesen. Spatial and temporal variability of rainfall
  and their effects on hydrological response in urban areas – a review. Hydrol. Earth Syst. Sci., 21(7):
  3859–3878, 2017. doi: 10.5194/hess-21-3859-2017

C. A. T. Ferro and D. B. Stephenson. Extremal dependence indices: Improved verification measures
  for deterministic forecasts of rare binary events. Wea. Forecasting, 26(5):699–713, 2011. doi:
  10.1175/WAF-D-10-05030.1

GloH2O. MSWEP: Multi-source weighted-ensemble precipitation documentation and version history
  (V3.16). https://www.gloh2o.org/mswep/, 2026. Release notes.

M. Grecu, W. S. Olson, S. J. Munchak, S. Ringerud, L. Liao, Z. Haddad, B. L. Kelley, and S. F.
 McLaughlin. The GPM combined algorithm. J. Atmos. Oceanic Technol., 33(10):2225–2245, 2016.
 doi: 10.1175/JTECH-D-16-0019.1

A. Hamada and Y. N. Takayabu. Improvements in detection of light precipitation with the Global
  Precipitation Measurement Dual-Frequency Precipitation Radar (GPM DPR). J. Atmos. Oceanic
  Technol., 33(4):653–667, 2016. doi: 10.1175/JTECH-D-15-0097.1

H. Hersbach, B. Bell, P. Berrisford, S. Hirahara, A. Horányi, J. Muñoz-Sabater, J. Nicolas, C. Peubey,
  R. Radu, D. Schepers, A. Simmons, C. Soci, S. Abdalla, X. Abellan, G. Balsamo, P. Bechtold, G. Biavati,
  J. Bidlot, M. Bonavita, G. De Chiara, P. Dahlgren, D. Dee, M. Diamantakis, R. Dragani, J. Flemming,
  R. Forbes, M. Fuentes, A. Geer, L. Haimberger, S. Healy, R. J. Hogan, E. Hólm, M. Janisková, S. Keeley,

                                                                                                        17

## Page 18

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



  P. Laloyaux, P. Lopez, C. Lupu, G. Radnoti, P. de Rosnay, I. Rozum, F. Vamborg, S. Villaume, and
  J.-N. Thépaut. The ERA5 global reanalysis. Q. J. R. Meteorol. Soc., 146(730):1999–2049, 2020.
  doi: 10.1002/qj.3803

R. W. Higgins, Y. Yao, E. S. Yarosh, J. E. Janowiak, and K. C. Mo. Influence of the Great Plains low-level
  jet on summertime precipitation and moisture transport over the central United States. J. Climate,
  10(3):481–507, 1997. doi: 10.1175/1520-0442(1997)010<0481:IOTGPL>2.0.CO;2

A. Y. Hou, R. K. Kakar, S. Neeck, A. A. Azarbarzin, C. D. Kummerow, M. Kojima, R. Oki, K. Nakamura,
  and T. Iguchi. The Global Precipitation Measurement mission. Bull. Amer. Meteor. Soc., 95(5):
  701–722, 2014. doi: 10.1175/BAMS-D-13-00164.1

K.-l. Hsu, X. Gao, S. Sorooshian, and H. V. Gupta. Precipitation estimation from remotely sensed
  information using artificial neural networks. J. Appl. Meteor., 36(9):1176–1190, 1997. doi:
  10.1175/1520-0450(1997)036<1176:PEFRSI>2.0.CO;2

G. J. Huffman, D. T. Bolvin, D. Braithwaite, K. Hsu, R. Joyce, C. Kidd, E. J. Nelkin, S. Sorooshian,
  E. F. Stocker, J. Tan, D. B. Wolff, and P. Xie. Integrated Multi-satellitE Retrievals for the Global
  Precipitation Measurement (GPM) mission (IMERG). In V. Levizzani, C. Kidd, D. B. Kirschbaum,
  C. D. Kummerow, K. Nakamura, and F. J. Turk, editors, Satellite Precipitation Measurement, volume 1,
  pages 343–353. Springer, 2020. doi: 10.1007/978-3-030-24568-9_19

G. J. Huffman, D. T. Bolvin, R. Joyce, O. A. Kelley, E. J. Nelkin, J. Tan, D. C. Watters, and B. J. West.
  Integrated Multi-satellitE Retrievals for GPM (IMERG) technical documentation. Technical report,
  NASA GSFC, 2023. URL https://gpm.nasa.gov/resources/documents/imerg-v07-tec
  hnical-documentation. Version 07.
G. J. Huffman, D. T. Bolvin, R. Joyce, O. A. Kelley, E. J. Nelkin, A. Portier, E. F. Stocker, J. Tan, D. C.
  Watters, and B. J. West. IMERG V07 release notes. Technical report, NASA GSFC, 2024. URL
  https://gpm.nasa.gov/resources/documents/imerg-v07-release-notes.
T. Iguchi, S. Seto, R. Meneghini, N. Yoshida, J. Awaka, M. Le, V. Chandrasekar, S. Brodzik, S. Tanelli,
   K. Kanemaru, T. Masaki, T. Kubota, and N. Takahashi. GPM/DPR level-2 algorithm theoretical basis
   document. Technical report, JAXA and NASA GSFC, 2024. URL https://gpm.nasa.gov/resou
   rces/documents/gpm-dpr-level-2-algorithm-theoretical-basis-document-atbd.
   Revised July 2024.

M. Iturbide, J. M. Gutiérrez, L. M. Alves, J. Bedia, R. Cerezo-Mota, E. Cimadevilla, A. S. Cofiño,
 A. Di Luca, S. H. Faria, I. V. Gorodetskaya, M. Hauser, S. Herrera, K. Hennessy, H. T. Hewitt, R. G.
 Jones, S. Krakovska, R. Manzanas, D. Martínez-Castro, G. T. Narisma, I. S. Nurhati, I. Pinto, S. I.
 Seneviratne, B. van den Hurk, and C. S. Vera. An update of IPCC climate reference regions for
 subcontinental analysis of climate model data: Definition and aggregated datasets. Earth Syst. Sci.
 Data, 12(4):2959–2970, 2020. doi: 10.5194/essd-12-2959-2020

K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein. Muon: An optimizer for
  hidden layers in neural networks. https://kellerjordan.github.io/posts/muon/, 2024.
  Blog post.

R. J. Joyce, J. E. Janowiak, P. A. Arkin, and P. Xie. CMORPH: A method that produces global precipita-
  tion estimates from passive microwave and infrared data at high spatial and temporal resolution. J.
  Hydrometeor., 5(3):487–503, 2004. doi: 10.1175/1525-7541(2004)005<0487:CAMTPG>2.0.CO;2

D. Kavetski, G. Kuczera, and S. W. Franks. Bayesian analysis of input uncertainty in hydrological
  modeling: 1. Theory. Water Resour. Res., 42(3):W03407, 2006. doi: 10.1029/2005WR004368

                                                                                                        18

## Page 19

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



K. R. Knapp, S. Ansari, C. L. Bain, M. A. Bourassa, M. J. Dickinson, C. Funk, C. N. Helms, C. C. Hennon,
  C. D. Holmes, G. J. Huffman, J. P. Kossin, H.-T. Lee, A. Loew, and G. Magnusdottir. Globally gridded
   satellite observations for climate studies. Bull. Amer. Meteor. Soc., 92(7):893–907, 2011. doi:
  10.1175/2011BAMS3039.1

S. Kobayashi, Y. Ota, Y. Harada, A. Ebita, M. Moriya, H. Onoda, K. Onogi, H. Kamahori, C. Kobayashi,
   H. Endo, K. Miyaoka, and K. Takahashi. The JRA-55 reanalysis: General specifications and basic
   characteristics. J. Meteor. Soc. Japan, 93(1):5–48, 2015. doi: 10.2151/jmsj.2015-001

D. Kochkov, J. Yuval, I. Langmore, P. Norgaard, J. Smith, G. Mooers, M. Klöwer, J. Lottes, S. Rasp,
  P. Düben, S. Hatfield, P. Battaglia, A. Sanchez-Gonzalez, M. Willson, M. P. Brenner, and S. Hoyer.
  Neural general circulation models for weather and climate. Nature, 632(8027):1060–1066, 2024.
  doi: 10.1038/s41586-024-07744-y

F. Kratzert, D. Klotz, S. Hochreiter, and G. S. Nearing. A note on leveraging synergy in multiple
   meteorological data sets with deep learning for rainfall–runoff modeling. Hydrol. Earth Syst. Sci.,
   25(5):2685–2703, 2021. doi: 10.5194/hess-25-2685-2021

R. Lam, A. Sanchez-Gonzalez, M. Willson, P. Wirnsberger, M. Fortunato, F. Alet, S. Ravuri, T. Ewalds,
  Z. Eaton-Rosen, W. Hu, A. Merose, S. Hoyer, G. Holland, O. Vinyals, J. Stott, A. Pritzel, S. Mohamed,
  and P. Battaglia. Learning skillful medium-range global weather forecasting. Science, 382(6677):
  1416–1421, 2023. doi: 10.1126/science.adi2336

S. Lang, M. Alexe, M. Chantry, J. Dramsch, F. Pinault, B. Raoult, M. C. A. Clare, C. Lessig, M. Maier-
   Gerber, L. Magnusson, Z. Ben Bouallègue, A. Prieto Nemesio, P. D. Dueben, A. Brown, F. Pap-
   penberger, and F. Rabier. AIFS – ECMWF’s data-driven forecasting system. arXiv preprint
   arXiv:2406.01465, 2024. doi: 10.48550/arXiv.2406.01465

D. A. Lavers, A. Simmons, F. Vamborg, and M. J. Rodwell. An evaluation of ERA5 precipitation for
  climate monitoring. Q. J. R. Meteorol. Soc., 148(748):3152–3165, 2022. doi: 10.1002/qj.4351

R. Li, C. Guilloteau, P.-E. Kirstetter, and E. Foufoula-Georgiou. How well does the IMERG satellite
  precipitation product capture the timing of precipitation events? J. Hydrol., 620:129563, 2023.
  doi: 10.1016/j.jhydrol.2023.129563

Z. Ma, J. Xu, B. Dong, X. Hu, H. Hu, S. Yan, S. Zhu, K. He, Z. Shi, Y. Chen, X. Fang, Q. Zhang, S. Gu,
   and F. Weng. GMCP: A fully global multisource merging-and-calibration precipitation dataset
  (1-hourly, 0.1◦ , global, 2000–the present). Bull. Amer. Meteor. Soc., 106(4):E596–E624, 2025. doi:
  10.1175/BAMS-D-24-0051.1

Y. Makihara. A method for improving radar estimates of precipitation by comparing data from radars
   and raingauges. J. Meteor. Soc. Japan, 74(4):459–480, 1996. doi: 10.2151/jmsj1965.74.4_459

T. Mo. Prelaunch calibration of the Advanced Microwave Sounding Unit-A for NOAA-K. IEEE Trans.
   Microwave Theory Tech., 44(8):1460–1469, 1996. doi: 10.1109/22.536029

P. Nguyen, M. Ombadi, V. A. Gorooh, E. J. Shearer, M. Sadeghi, S. Sorooshian, K. Hsu, D. Bolvin, and
   M. F. Ralph. PERSIANN Dynamic Infrared–Rain Rate (PDIR-Now): A near-real-time, quasi-global
   satellite precipitation dataset. J. Hydrometeor., 21(12):2893–2906, 2020. doi: 10.1175/JHM-D-20-
   0177.1

S. E. Nicholson. The ITCZ and the seasonal cycle over equatorial Africa. Bull. Amer. Meteor. Soc., 99
  (2):337–348, 2018. doi: 10.1175/BAMS-D-16-0287.1


                                                                                                        19

## Page 20

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



A. Overeem, E. van den Besselaar, G. van der Schrier, J. F. Meirink, E. van der Plas, and H. Leijnse.
  EURADCLIM: The European climatological high-resolution gauge-adjusted radar precipitation
  dataset. Earth Syst. Sci. Data, 15(3):1441–1464, 2023. doi: 10.5194/essd-15-1441-2023

A. Portier, J. Reed, J. Tan, and G. J. Huffman. FAQ for IMERG V07 applications users. Technical report,
  NASA GSFC, 2025. URL https://gpm.nasa.gov/resources/documents/imerg-v07-faq
 -applications-users.
I. Price, A. Sanchez-Gonzalez, F. Alet, T. R. Andersson, A. El-Kadi, D. Masters, T. Ewalds, J. Stott,
   S. Mohamed, P. Battaglia, R. Lam, and M. Willson. Probabilistic weather forecasting with machine
   learning. Nature, 637(8044):84–90, 2025. doi: 10.1038/s41586-024-08252-9

S. Rasp, B. Babenko, D. Masters, A. El-Kadi, S. Merchant, G. Shalev, I. Price, F. Zyda, R. Lam,
  S. Shysheya, M. Willson, S. Markou, S. Agrawal, S. Vora, M. A. Hassen, S. Mak, T. R. Andersson,
  M. Bela, A. Uddin, N. Peled Levi, B. Gaiarin, F. Alet, A. Bell, P. Battaglia, and A. Sanchez-Gonzalez.
  WeatherNext 3: Increasing resolution and performance of global weather models with raw observa-
  tions. arXiv preprint arXiv:2609.03582, 2026. doi: 10.48550/arXiv.2609.03582

S. Ravuri, K. Lenc, M. Willson, D. Kangin, R. Lam, P. Mirowski, M. Fitzsimons, M. Athanassiadou,
   S. Kashem, S. Madge, R. Prudden, A. Mandhane, A. Clark, A. Brock, K. Simonyan, R. Hadsell,
   N. Robinson, E. Clancy, A. Arribas, and S. Mohamed. Skilful precipitation nowcasting using deep
   generative models of radar. Nature, 597(7878):672–677, 2021. doi: 10.1038/s41586-021-03854-z

N. M. Roberts and H. W. Lean. Scale-selective verification of rainfall accumulations from high-resolution
  forecasts of convective events. Mon. Wea. Rev., 136(1):78–97, 2008. doi: 10.1175/2007MWR2123.1

E. Saltikoff, K. Friedrich, J. Soderholm, K. Lengfeld, B. Nelson, A. Becker, R. Hollmann, B. Urban,
  M. Heistermann, and C. Tassone. An overview of using weather radar for climatological studies:
  Successes, challenges, and potential. Bull. Amer. Meteor. Soc., 100(9):1739–1752, 2019. doi:
  10.1175/BAMS-D-18-0166.1

U. Schneider, A. Becker, P. Finger, A. Meyer-Christoffer, M. Ziese, and B. Rudolf. GPCC’s new land
  surface precipitation climatology based on quality-controlled in situ data and its role in quantifying
  the global water cycle. Theor. Appl. Climatol., 115(1–2):15–40, 2014. doi: 10.1007/s00704-013-
  0860-x

C. K. Sønderby, L. Espeholt, J. Heek, M. Dehghani, A. Oliver, T. Salimans, S. Agrawal, J. Hickey, and
  N. Kalchbrenner. MetNet: A neural weather model for precipitation forecasting. arXiv preprint
  arXiv:2003.12140, 2020. doi: 10.48550/arXiv.2003.12140

G. L. Stephens, T. L’Ecuyer, R. Forbes, A. Gettelman, J.-C. Golaz, A. Bodas-Salcedo, K. Suzuki, P. Gabriel,
  and J. Haynes. Dreary state of precipitation in global models. J. Geophys. Res. Atmos., 115(D24):
  D24211, 2010. doi: 10.1029/2010JD014532

J. Su, C. Miao, F. W. Zwiers, H. E. Beck, P. Jones, Q. Sun, L. J. Slater, W. R. Berghuijs, Y. Wada,
   D. Rosenfeld, J. Gou, Y. Wu, P. Tarolli, P. Borrelli, P. Panagos, L. V. Alexander, Q. Zhang, J. Hu,
   S.-K. Min, L. Samaniego, Q. Duan, G. Destouni, J. A. Marengo, R. Modarres, and S. Sorooshian.
   Precipitation observing network gaps limit climate change impact assessment. Nature, 652(8108):
   119–125, 2026. doi: 10.1038/s41586-026-10300-5

Q. Sun, C. Miao, Q. Duan, H. Ashouri, S. Sorooshian, and K.-L. Hsu. A review of global precipitation
  data sets: Data sources, estimation, and intercomparisons. Rev. Geophys., 56(1):79–107, 2018. doi:
  10.1002/2017RG000574


                                                                                                        20

## Page 21

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



J. Tan, G. J. Huffman, D. T. Bolvin, E. J. Nelkin, and M. Rajagopal. SHARPEN: A scheme to restore
   the distribution of averaged precipitation fields. J. Hydrometeor., 22(8):2105–2116, 2021. doi:
   10.1175/JHM-D-20-0225.1

F. Wang and D. Tian. Hourly evaluation of eight gridded precipitation datasets over the contiguous
   United States: Intercomparison of satellite, radar, reanalysis, and merged products. J. Hydrometeor.,
   26(11):1717–1733, 2025. doi: 10.1175/JHM-D-25-0063.1

X. Wang, R. S. Alharbi, O. M. Baez-Villanueva, D. G. Miralles, J. Ma, S. Xu, M. F. McCabe, F. Pappen-
  berger, A. I. J. M. van Dijk, T. R. McVicar, L. Karthikeyan, H. J. Fowler, M. Pan, S. H. Gebrechorkos, and
  H. E. Beck. MSWEP V3: Machine learning-powered global precipitation estimates at 0.1◦ hourly res-
  olution (1979–present). arXiv preprint arXiv:2602.01436, 2026. doi: 10.48550/arXiv.2602.01436

F. Weng, X. Zou, X. Wang, S. Yang, and M. D. Goldberg. Introduction to Suomi National Polar-
   orbiting Partnership Advanced Technology Microwave Sounder for numerical weather predic-
   tion and tropical cyclone applications. J. Geophys. Res. Atmos., 117(D19):D19112, 2012. doi:
  10.1029/2012JD018144

J. Xu, Z. Ma, S. Yan, and J. Peng. Do ERA5 and ERA5-Land precipitation estimates outperform satellite-
   based precipitation products? A comprehensive comparison between state-of-the-art model-based
   and satellite-based precipitation products over mainland China. J. Hydrol., 605:127353, 2022. doi:
   10.1016/j.jhydrol.2021.127353

J. Zhang, K. Howard, C. Langston, B. Kaney, Y. Qi, L. Tang, H. Grams, Y. Wang, S. Cocks, S. Martinaitis,
   A. Arthur, K. Cooper, J. Brogden, and D. Kitzmiller. Multi-Radar Multi-Sensor (MRMS) quantitative
   precipitation estimation: Initial operating capabilities. Bull. Amer. Meteor. Soc., 97(4):621–638,
   2016. doi: 10.1175/BAMS-D-14-00174.1




                                                                                                         21

## Page 22

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



Appendix
A.1. Model Variants and Observational Strategy
The primary PARDIG product presented in the main text (denoted NRT, Near-Real-Time) is designed
for maximal precipitation retrieval quality in the modern satellite era and operates with low latency
for near-real-time global monitoring. However, a central strength of the PARDIG framework is its
modularity: the same underlying architecture can be paired with alternative observational streams
to address different operational and scientific needs, such as providing long historical records for
training and calibrating downstream models (denoted LR, Long Record).

Design Principles and the Dual-Variant Strategy

The choice of input variables in PARDIG is guided by their direct physical relevance to precipitation
processes, balanced against three practical considerations:

(1) Data quality and detail: Providing sufficient spatial and spectral resolution to capture cloud
    structure, atmospheric moisture, and localized storm development.
(2) Historical record length: Extending the precipitation record across multiple decades.
(3) Real-time operational availability: Ensuring inputs are available with minimal latency for
    near-real-time global monitoring and forecasting.

   Because no single observational suite simultaneously satisfies all three requirements, we develop
two complementary model configurations (Table A.1.1):

• PARDIG-NRT (HRES + SatWeave) is optimized for maximum real-time skill and fine spatial detail.
  It ingests high-resolution operational ECMWF HRES short-range forecast fields (0.1◦ and 0.25◦
  surface grids, 0.25◦ upper-air) alongside modern 11-channel SatWeave geostationary satellite
  composites at 30-minute cadence (covering visible, water vapor, and thermal infrared channels),
  available from 2016 to the present.
• PARDIG-LR (ERA5 + GridSat-B1 + Passive Microwave) extends the inferred global precipitation
  record back to 1999. It couples ERA5 reanalysis fields with NOAA GridSat-B1 3-channel geosta-
  tionary imagery and polar-orbiting passive microwave sounder observations. While PARDIG-LR is
  trained in the GPM era (2014–2023, when GPM CORRA target observations are available), all of
  its input streams are available during 1999–2023 (constrained by the coverage of our microwave
  sounder record), allowing the trained model to be applied retrospectively at inference across
  the 25-year period. PARDIG-LR supports historical reanalysis, hydrological, and model-training
  applications requiring extended records, though multi-decadal shifts in early satellite constellation
  coverage induce a distributional shift prior to 2008 that should be accounted for when using these
  earlier years (Appendix A.7.2).

Table A.1.1 | Overview of PARDIG model variants.

Variant      Analysis                                      Geostationary                            Microwave Sounders       Period
PARDIG-NRT   HRES (0.25◦ upper-air, 0.1◦ +0.25◦ surface)   SatWeave (11 ch, 0.1◦ +0.25◦ , 30-min)   —                        2016–present
PARDIG-LR    ERA5 (0.25◦ )                                 GridSat-B1 (3 ch, 0.25◦ , 3-hourly)      Hourly mosaic (0.25◦ )   1999–2023




Shared Architecture and Modeling Foundations

Despite their distinct input configurations, PARDIG-NRT and PARDIG-LR share an identical core
learning pipeline:

                                                                                                                                      22

## Page 23

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



• Both models use the identical Graph-Mesh Transformer architecture and are trained independently
  on the same GPM CORRA target observations (with PARDIG-LR trained on scenes from March
  2014 onwards).
• Both variants utilize the same categorical cross-entropy loss and Quantitative Precipitation Esti-
  mation (QPE) formulation, converting predicted probability distributions over 14 intensity bins
  into deterministic rain rates (with variant-specific calibrated exceedance thresholds detailed in
  Appendix A.3).
• For PARDIG-LR, all inputs are ingested at 0.25◦ resolution without a separate 0.1◦ input stream;
  dense inference is still performed on a 0.1◦ grid to ensure spatial consistency with the primary
  PARDIG-NRT dataset.

Exclusion of Existing Precipitation Products and Ground Networks

A natural design question is why existing satellite precipitation products are not used as input. Because
PARDIG is trained exclusively on GPM CORRA data (each co-located with a GMI overpass), IMERG
achieves its highest accuracy precisely where PARDIG’s training targets are available but not at the
arbitrary inference query points, when GMI is typically absent. Ingesting raw radiances instead
(e.g., ATMS and AMSU-A/MHS in PARDIG-LR) lets the model learn an end-to-end mapping from
primary observations to precipitation, avoiding this co-location bias. In preliminary experiments,
including IMERG as an input indeed led the model to over-rely on it during training, thereby improving
performance against the GPM target while degrading skill against independent benchmarks.
    A distinct design decision is the exclusion of ground-based radars and gauges from both model
inputs and training targets. Because ground networks cover only a small fraction of the globe and
virtually no ocean regions, supervising a model on ground radar or gauge targets either restricts the
domain regionally, inherits cross-network calibration differences, or requires the model to extrapolate
spatially to oceans and climate regimes where such targets are never observed (Cannon et al., 2026).
Excluding ground observations from inputs and post-hoc adjustments as well, and relying instead on
spaceborne radar alongside globally continuous satellite and reanalysis inputs, provides a uniform
formulation across land and sea while preserving all ground-based networks as independent evaluation
benchmarks.


A.2. Observational Data Streams and Input Channel Specifications
This section details the primary data streams ingested by the PARDIG-NRT and PARDIG-LR model
variants, summarized in Table A.2.1.

Input Dataset Descriptions and Processing

Atmospheric state fields. For PARDIG-NRT, we use upper-air fields across 13 pressure levels at 0.25◦
resolution (1-hour cadence) from ECMWF operational HRES short-range forecasts, alongside dynamic
surface variables at both 0.25◦ and 0.1◦ . For PARDIG-LR, ERA5 reanalysis (Hersbach et al., 2020)
provides the same upper-air state and surface fields at 0.25◦ , supplemented by five additional single-
level fields (TCWV, CAPE, surface pressure, SST, and total precipitation). While these additional five
variables are readily available in the retrospective ERA5 archive (and help compensate for PARDIG-
LR’s coarser satellite inputs), they are omitted in PARDIG-NRT so that the model relies only on
instantaneous, globally continuous state fields that are consistently available across our existing
operational HRES stream. Both variants also ingest four static surface fields from the respective
source datasets (Table A.2.1).


                                                                                                        23

## Page 24

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



    Geostationary satellite imagery. PARDIG-NRT ingests 11 spectral channels from SatWeave
(https://developers.google.com/weathernext/guides/satweave) at 30-minute cadence,
spanning visible through thermal infrared wavelengths (Table A.2.1) and regridded to both 0.25◦ and
0.1◦ from 2016 to the present. SatWeave merges the calibrated imagery available from operational
geostationary satellites (GOES, Meteosat, and Himawari) into a single global mosaic. Note that
the SatWeave configuration ingested by PARDIG-NRT differs from the concurrently released public
SatWeave dataset (0.1◦ , 17 channels; 30-minute cadence for 2016–2025 and 1-hour cadence from
2026 onward): PARDIG-NRT uses 30-minute imagery on dual grids (0.1◦ and 0.25◦ ) and an 11-
channel subset. Because SatWeave is available from 2016 onward, PARDIG-LR instead uses standalone
NOAA GridSat-B1 (Knapp et al., 2011), which provides 3-channel geostationary imagery (visible,
water vapor, and thermal infrared; native 0.07◦ resolution, regridded to 0.25◦ ) at 3-hourly intervals
extending back to the early satellite era.
    Polar-orbiting passive microwave sounder mosaic. PARDIG-LR ingests hourly global composite
mosaics of brightness temperatures from polar-orbiting microwave sounders (ATMS on Suomi-NPP
and NOAA-20/21 (Weng et al., 2012), and AMSU-A (Mo, 1996) and MHS (Bonsignori, 2007) on
MetOp and NOAA POES), providing direct hydrometeor and temperature/moisture profile information
via 17 combined sounding and window channels (Table A.2.1). Microwave mosaics are not included
in PARDIG-NRT; their real-time integration will require additional infrastructure work.


A.3. Quantitative Precipitation Estimation (QPE) Details
The PARDIG model outputs a categorical probability distribution over 𝐾 = 14 precipitation intensity
bins rather than directly regressing scalar rain rates. The Quantitative Precipitation Estimation (QPE)
procedure converts these predicted discrete probability distributions into deterministic precipitation
rate estimates (in mm/h).


A.3.1. Bin Discretization and Classification Formulation

During training, GPM precipitation intensity is discretized into 𝐾 = 14 bins using 15 bin boundaries
b = [ 𝑏0 , . . . , 𝑏14 ], defined as:

b = [0, 0.01, 0.1, 0.2, 1.0, 1.6, 2.4, 4.0, 7.0, 15.0, 25.0, 35.0, 50.0, 75.0, 100.0]                   (in mm/h).
                                                                                                             (A.3.1)
Bin 𝑖 ∈ {0, . . . , 13} corresponds to the precipitation rate interval [ 𝑏𝑖 , 𝑏𝑖+1 ), where 𝑖 = 0 ([0, 0.01) mm/h)
represents the dry regime and observations exceeding 100.0 mm/h are assigned to the uppermost bin
(𝑖 = 13).
      For any query location 𝑥 and timestep 𝑡 , the decoder produces unnormalized logits z( 𝑥, 𝑡 ) =
[ 𝑧0 , . . . , 𝑧13 ] ∈ ℝ14 . Categorical class probabilities p( 𝑥, 𝑡 ) = [ 𝑝0 , . . . , 𝑝13 ] are computed via the
softmax function:
                                                           exp( 𝑧 𝑖 ( 𝑥, 𝑡 ))
                                           𝑝𝑖 ( 𝑥, 𝑡 ) = Í13                     .                         (A.3.2)
                                                          𝑗=0 exp( 𝑧 𝑗 ( 𝑥, 𝑡 ))

During training, the objective is standard multi-class cross-entropy loss against the one-hot encoded
ground truth bin index corresponding to the observed GPM CORRA surface rate.


A.3.2. Exceedance Probabilities and Calibrated Decision Thresholds

To convert the predicted bin probabilities into deterministic rates without underestimating heavy
precipitation, PARDIG uses an exceedance probability formulation. Exceedance probabilities are

                                                                                                                 24

## Page 25

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Table A.2.1 | Input channel specifications for PARDIG model variants. Summary of atmospheric
state analyses, static surface fields, and satellite observations ingested by PARDIG-NRT and PARDIG-
LR. Upper-air fields span 13 standard pressure levels (50–1000 hPa).

Variable Group    Variables / Channels                                Source               Input              NRT   LR
                                                                      Dataset              Resolution
Atmospheric State Analyses
Upper-Air State z, t, q, u, v, w                                      HRES / ERA5          0.25◦ , 1-hour     ✓     ✓
(13 levels)     Levels: 50, 100, 150, 200, 250, 300, 400,
                500, 600, 700, 850, 925, 1000 hPa
Surface State &   2t, 2d, 10u, 10v, 100u, 100v, msl, tcc, hcc, HRES / ERA5                 0.1◦ +0.25◦ /      ✓     ✓
Forcing           mcc, lcc, tisr, diurnal & seasonal progress                              0.25◦ , 1-hour
                  (sin/cos)
Additional ERA5   tcwv, cape, sp, sst, tp                             ERA5                 0.25◦ , 1-hour     —     ✓
Surface Fields
Static Surface Fields
Topography &      Surface Geopotential / Elevation,                   HRES / ERA5          0.1◦ +0.25◦ /      ✓     ✓
Land Cover        Land-Sea Mask                                                            0.25◦ , static
Sub-grid          Orography Std Dev (𝜎orog ), Lake Cover              HRES / ERA5          0.25◦ , static     ✓     ✓
Orography &       fraction
Lakes
Satellite Observations
SatWeave          11 channels (0.64, 0.86, 1.61, 3.83, 6.20, SatWeave                      0.1◦ +0.25◦ ,      ✓     —
Geostationary     7.33, 8.59, 9.62, 11.20, 12.40, 13.30 𝜇 m)                               30m
Mosaic
GridSat-B1        3 channels (0.6 𝜇 m VIS, 6.7 𝜇 m WV,                GridSat-B1           0.25◦ , 3-hourly   —     ✓
Imagery           11.0 𝜇 m IR)
Microwave         17 combined sounding and window                     ATMS,                0.25◦ , 1-hour     —     ✓
Sounder Mosaic    channels (23.8, 31.4 GHz; 12 channels at            AMSU-A, MHS
                  50.3–57.3 GHz O2 ; 88.2/89.0 GHz;
                  183.31 ± 1.0, 183.31 ± 3.0 GHz H2 O)




                                                                                                                    25

## Page 26

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



defined for the 13 interior bin boundaries 𝑏𝑘 (𝑘 ∈ {1, . . . , 13}, spanning 0.01 to 75.0 mm/h), where
𝐸 𝑘 ( 𝑥, 𝑡 ) = 𝑃 (precip ≥ 𝑏𝑘 ) is computed as the tail sum:

                                                                  13
                                                                  ∑︁
                                                 𝐸 𝑘 ( 𝑥, 𝑡 ) =         𝑝 𝑗 ( 𝑥, 𝑡 ) .                                  (A.3.3)
                                                                  𝑗=𝑘


By definition, 1 ≥ 𝐸1 ≥ 𝐸2 ≥ · · · ≥ 𝐸13 ≥ 0; if none of these thresholds is crossed, the pixel is assigned
a precipitation rate of 0 mm/h.
    Applying a fixed probability threshold of 0.5 across all bins corresponds to extracting the (interpo-
lated) median of the predicted distribution. However, because the predicted distributions are heavily
skewed toward dry and light-rain bins, exceedance probabilities rarely reach 0.5 (especially at higher
rain rates), so the median systematically underestimates both rain occurrence and intensity. Instead,
a set of calibrated probability decision thresholds 𝝉 = [ 𝜏1 , 𝜏2 , . . . , 𝜏13 ] with 𝜏𝑘 ∈ (0, 1) is defined for
each model variant (Table A.3.1). Within the 1–25 mm/h range, these thresholds are chosen so that
the reconstructed precipitation rate distribution approximately matches the GPM CORRA ground-
truth distribution while maintaining distributional consistency between PARDIG-NRT and PARDIG-LR
(Appendix A.7). Outside this range, we keep the boundary threshold values constant (𝜏𝑘 = 𝜏1 mm/h
for 𝑏𝑘 < 1 mm/h, and 𝜏𝑘 = 𝜏25 mm/h for 𝑏𝑘 > 25 mm/h) as a reasonable first approximation: below
1 mm/h, GPM is known to underestimate light drizzle (Hamada and Takayabu, 2016; Iguchi et al.,
2024), whereas instantaneous rates above 25 mm/h are sufficiently rare that direct distributional
matching becomes noisy.
    Many other options for translating the categorical probability distribution to a deterministic rate
exist (e.g., taking the distribution mean, or a fixed percentile). We leave the investigation of such
approaches, along with their potential benefits and drawbacks, as future work.

Table A.3.1 | Calibrated exceedance probability decision thresholds (𝜏𝑘 ) for PARDIG model
variants. Thresholds are chosen to align the reconstructed precipitation rate distribution with
GPM CORRA observations across 1–25 mm/h rain rates while maintaining distributional consistency
between PARDIG-NRT and PARDIG-LR.

Variant                                          Precipitation Rate Threshold 𝑏𝑘 (mm/h)
               0.01     0.1      0.2      1.0       1.6       2.4            4.0         7.0    15.0   25.0   35.0   50.0   75.0
PARDIG-NRT     0.32    0.32     0.32      0.32     0.32       0.34          0.34         0.30   0.22   0.16   0.16   0.16   0.16
PARDIG-LR      0.28    0.28     0.28      0.28     0.28       0.28          0.30         0.26   0.16   0.14   0.14   0.14   0.14



A.3.3. Deterministic Rate Reconstruction

Given the computed exceedance probabilities { 𝐸 𝑘 }13   𝑘=1
                                                            and calibration thresholds {𝜏𝑘 }13
                                                                                            𝑘=1
                                                                                                (Table A.3.1),
the deterministic precipitation rate 𝑟 ( 𝑥, 𝑡 ) is reconstructed as follows:

1. Highest exceeded threshold determination: Identify the highest threshold index 𝑘∗ for which
   the exceedance probability equals or exceeds its calibrated decision threshold:

                                     𝑘∗ = max { 𝑘 ∈ {1, . . . , 13} | 𝐸 𝑘 ( 𝑥, 𝑡 ) ≥ 𝜏𝑘 } .                             (A.3.4)

   Because 𝜏𝑘 is not fixed, a higher bin can occasionally exceed its threshold even if a lower bin does
   not. Taking the maximum index 𝑘∗ resolves this non-monotonicity. If no threshold is exceeded
   ( 𝐸 𝑘 < 𝜏𝑘 for all 𝑘 ≥ 1), the pixel is classified as dry, and 𝑟 ( 𝑥, 𝑡 ) = 0 mm/h.


                                                                                                                             26

## Page 27

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



2. Continuous interval interpolation: When 1 ≤ 𝑘∗ ≤ 12, the continuous rate is computed by
   interpolating between bin boundary 𝑏𝑘∗ and the next boundary 𝑏𝑘∗ +1 . The interpolation weight 𝛼𝑘∗
   balances the surplus probability of bin 𝑘∗ (Δover = 𝐸 𝑘∗ − 𝜏𝑘∗ ) against the probability deficit of the
   subsequent bin 𝑘∗ + 1 (Δunder = 𝜏𝑘∗ +1 − 𝐸 𝑘∗ +1 ):
                                                 Δover                    𝐸 𝑘∗ − 𝜏 𝑘∗
                                   𝛼 𝑘∗ =                  =                                       ,          (A.3.5)
                                            Δover + Δunder   ( 𝐸 𝑘∗ − 𝜏𝑘∗ ) + ( 𝜏𝑘∗ +1 − 𝐸 𝑘∗ +1 )
   yielding the reconstructed precipitation rate:

                                                𝑟 ( 𝑥, 𝑡 ) = 𝑏𝑘∗ + 𝛼𝑘∗ · ( 𝑏𝑘∗ +1 − 𝑏𝑘∗ ) .                   (A.3.6)

   Intuitively, if the exceedance probability barely clears the threshold (Δover ≈ 0), 𝛼𝑘∗ ≈ 0 and
   the rate sits near the lower boundary 𝑏𝑘∗ ; conversely, if the probability is close to triggering
   the next threshold (Δunder ≈ 0), 𝛼𝑘∗ ≈ 1 and the estimate approaches 𝑏𝑘∗ +1 . If the uppermost
   threshold (𝑘∗ = 13, 𝑏13 = 75.0 mm/h) is exceeded, we do not interpolate further and simply cap
   the reconstructed instantaneous rate at 𝑟 ( 𝑥, 𝑡 ) = 75.0 mm/h (note that point-level quantitative
   skill at such extreme instantaneous rates is limited in any case).


A.3.4. Sub-Hourly Inference and Temporal Accumulation

Although the coordinate-query decoder is trained on GPM observations across [ 𝑡0 −60 min, 𝑡0 +60 min]
and can be sampled at arbitrary relative times within that window, at each hourly inference cycle
initialized at 𝑡0 we generate dense instantaneous precipitation fields at the four 15-minute offsets
closest to 𝑡0 :
                           𝑡 ∈ {𝑡0 − 15 min, 𝑡0 , 𝑡0 + 15 min, 𝑡0 + 30 min} .                  (A.3.7)
Querying this central 1-hour sub-window tiles successive hourly cycles continuously at 15-minute
cadence while avoiding minor skill degradation toward the ±60 min edges of the training window.
Between the two boundary candidates (−30 min and +30 min), both yield nearly identical skill, so
we select +30 min to extend each cycle’s outputs 15 minutes further forward in real time and reduce
operational latency; retrieval skill remains uniform across all four selected offsets (Appendix A.12.2).
   To compute hourly precipitation accumulations ( 𝑅1h in mm) for the 1-hourly evaluation, PARDIG
averages four consecutive 15-minute instantaneous rates using a right-labeled convention:
                         1
                           𝑟 ( 𝑥, 𝑡0 − 45 min) + 𝑟 ( 𝑥, 𝑡0 − 30 min) + 𝑟 ( 𝑥, 𝑡0 − 15 min) + 𝑟 ( 𝑥, 𝑡0 ) ,    (A.3.8)
                                                                                                        
       𝑅1h ( 𝑥, 𝑡0 ) =
                         4
representing accumulated precipitation over the preceding interval ( 𝑡0 − 1 h, 𝑡0 ].5 Because of this
right-labeled definition, each hourly accumulation integrates data across two successive inference
cycles: the earlier two timestamps (𝑡0 − 45 min and 𝑡0 − 30 min) originate from the cycle initialized
at 𝑡0 − 1 h, while the latter two (𝑡0 − 15 min and 𝑡0 ) originate from the cycle initialized at 𝑡0 .


A.4. Model Architecture and Training Details

A.4.1. Graph-Mesh Transformer Architecture

PARDIG uses the same core encoder–processor–decoder architecture as a single step of WeatherNext 3
(Rasp et al., 2026), but predicts marginal probability distributions directly over discrete intensity bins
   5Other aggregation weights over the 15-minute instantaneous estimates can also be used; while all hourly evaluations

here use this equal-weighted average over {−45, −30, −15, 0} min, we noted in later checks that trapezoidal weighting
( 81 [1, 2, 2, 2, 1] over {−60, −45, −30, −15, 0} min) can yield modestly better hourly scores.


                                                                                                                    27

## Page 28

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



via cross-entropy in a single noise-free forward pass (rather than generating ensemble samples via
Functional Generative Network noise conditioning, epistemic dropout, and CRPS), uses a smaller
model capacity (16 mesh transformer layers with latent dimension 𝑑 = 512, compared to 32 layers
with 𝑑 = 1024 in WeatherNext 3, and width 512 instead of 768 in the convolutional and query-head
networks), omits gridded and cyclone output heads while repurposing the station coordinate-query
output head to predict 14-bin GPM CORRA precipitation marginals (conditioned at the query point
only on coordinates and relative time offset rather than station elevation and land/sea metadata), and
is trained from scratch in a single 20,000-step stage rather than through WeatherNext 3’s multi-stage
resolution and autoregressive rollout curriculum. To summarize, the core network operates on a
level-6 refined icosahedral mesh (40,962 nodes) and processes data through three sequential stages:

1. Encoder (Grid → Mesh): Regular latitude-longitude grid inputs at 0.25◦ (and 0.1◦ for PARDIG-
   NRT) are mapped onto the icosahedral mesh using a single-step message-passing graph neural
   network (GNN). Each grid point connects to nearby mesh nodes via ball-query search with a radius
   of 0.6× the longest mesh edge length, and edge features (encoded into a 32-dimensional latent
   vector) capture the 3D scalar and vector distances and relative latitude/longitude displacements
   between grid and mesh nodes. For the PARDIG-NRT variant, a separate 0.1◦ grid encoder processes
   the higher-resolution surface and geostationary channels, providing additional spatial detail for
   convective-scale features.
2. Processor (Mesh → Mesh): The mesh representation is refined through 16 layers of sparse
   transformer attention (4 attention heads, head dimension 128, feed-forward hidden dimension
   2048, no dropout). Each layer’s attention spans a 𝑘-hop mesh neighborhood with 𝑘 = 26−1 = 32
   hops (at a mean mesh edge length of ∼110 km, corresponding to ∼3,500 km per layer), giving
   each layer access to a synoptic-scale neighborhood and yielding a global receptive field across the
   16 layers.
3. Decoder (Mesh → Latent Grid → Points): Following WeatherNext 3, the processed mesh
   representation is first decoded back onto a latitude-longitude latent grid (0.1◦ resolution for
   PARDIG-NRT and 0.25◦ for PARDIG-LR) via a single-step GNN using in-triangle connectivity
   (where each grid point receives messages from the three vertices of its enclosing mesh triangle,
   with 32-dimensional edge encodings), combined with the corresponding grid-level skip connections
   from the encoder, and refined on the grid by a 4-layer convolutional neural network (3 × 3 kernels,
   hidden dimension 512). To predict precipitation at any continuous query coordinate ( 𝑥, 𝑡 ), the
   output head bilinearly interpolates this refined latent grid to the spatial location 𝑥 , combines the
   interpolated features with an embedding of the relative query time offset, and maps the result
   through a 2-hidden-layer multilayer perceptron (MLP; hidden dimension 512, Swish activations)
   to produce 14 bin logits (bounded to (0, 10) via a scaled sigmoid before the softmax for training
   stability). During training, query coordinates are the sparse GPM footprint positions and times; at
   inference, the same output head is queried at every point on a regular 0.1◦ grid and 15-minute
   offset, producing a dense global field.


A.4.2. Training Setup and Optimization

PARDIG is trained on Google Cloud TPU v5p accelerators (also used for near-real-time inference) with
a global batch size of 32 for 20,000 steps (∼640, 000 training examples). Models are trained with the
Muon optimizer (Jordan et al., 2024) for weight matrices (≥2D parameters) and Adam for biases and
layer-norm scales (1D parameters), with 𝛽1 = 0.9, 𝛽2 = 0.95, weight decay 0.1, and global gradient
norm clipping at 32.0. The learning rate is warmed up linearly over 1,000 steps to a peak of 10−3
and decayed to 0 following a cosine schedule. The objective is standard categorical cross-entropy
over the 14 precipitation intensity bins against one-hot encoded GPM CORRA surface rain rates.

                                                                                                        28

## Page 29

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



A.5. Operational Pipeline and Latency
A single PARDIG inference pass at reference time 𝑡0 produces four instantaneous precipitation frames
at 𝑡0 − 15 min, 𝑡0 , 𝑡0 + 15 min, and 𝑡0 + 30 min (Figure 1). Each pass requires two categories of input:
(i) four hourly HRES fields corresponding to 𝑡0 − 2 h, 𝑡0 − 1 h, 𝑡0 , and 𝑡0 + 1 h (drawn from lead times
0–5 h of the 6-hourly HRES forecast cycles; see Section 2), and (ii) eight SatWeave geostationary
satellite mosaic frames spanning 𝑡0 − 120 min to 𝑡0 + 90 min at 30-minute cadence. The model outputs
are binned probability histograms over precipitation intensity; conversion to deterministic rain-rate
estimates is a separate post-processing step described in Appendix A.3.




Figure A.5.1 | Operational per-frame latency of PARDIG-NRT on 7 November 2026. (a) Publication
time in the public bucket versus valid time for all 96 15-minute frames, with 6-hourly HRES cycle
publication times (orange dashed). (b) Resulting latency versus valid time (mean 4.9 h); the small
bump at 21:45–22:30 UTC is a single inference run (𝑡0 = 22:00 UTC) that waited on slower-than-usual
SatWeave processing.

    In the operational configuration, PARDIG-NRT can run for any reference time 𝑡0 the moment both
required input streams become available, so operational availability is governed by the four daily HRES
forecast initialization cycles (00, 06, 12, and 18 UTC) and the latency of the SatWeave composites.
Once the inputs are present, the computation itself is fast: on a single Google Cloud TPU v5p chip,
the forward pass for all four 15-minute global 0.1◦ fields takes ∼3 seconds of accelerator compute
(∼2–2.5 minutes including loading model weights, reading the global HRES and SatWeave inputs,
and writing the raw outputs), and with on-demand job scheduling, QPE post-processing, and Cloud
Storage export, each run completes in roughly 10 minutes end-to-end. As an illustrative example,
when the 06 UTC HRES forecast becomes available around 12:00 UTC, SatWeave composites are
typically available up to approximately 11:30 UTC. This, in combination with data from the previous
HRES cycle, provides all required inputs for the six consecutive reference times from 𝑡0 = 05:00
through 𝑡0 = 10:00 UTC, allowing six parallel inference passes to produce 6 × 4 = 24 frames of
15-minute precipitation estimates covering 04:45 to 10:30 UTC. Taking all of the above into account,

                                                                                                        29

## Page 30

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



the end-to-end latency of PARDIG-NRT (from observation time to estimate availability) ranges from
roughly 2 to 8 hours, depending on where a given output falls within the HRES window. In principle,
lower latency could be achieved by using longer HRES forecast lead times (up to 12 hours from the
preceding initialization cycle) alongside real-time SatWeave imagery, trading some accuracy for faster
availability. Measured over a representative day (7 November 2026), per-frame latency from valid
time to publication in the public bucket ranged from 2.2 to 7.6 hours (mean 4.9 hours), following a
sawtooth set by the HRES publication times (Figure A.5.1).


A.6. Ground truth data

A.6.1. MRMS

We use the Multi-Radar Multi-Sensor (MRMS) Quantitative Precipitation Estimate Pass-2 product for
independent evaluation (Zhang et al., 2016). This product provides hourly precipitation fields that
have additionally been calibrated against rain gauges. We exclude areas with a low radar quality for
evaluation to ensure we only evaluate against high-quality data. We subsample the native 0.01◦ data
to 0.05◦ for computational reasons. For the sub-hourly evaluations in Appendix A.12, we additionally
use the MRMS Instantaneous Precipitation Rate product, which provides radar-only instantaneous
surface precipitation rates; throughout the paper, we refer to the hourly gauge-adjusted Pass-2 product
simply as MRMS and the instantaneous product as MRMS Instantaneous Precipitation Rate (or MRMS
Rate).

A.6.2. EURADCLIM

EURADCLIM provides calibrated radar observations over Europe (Overeem et al., 2023). The native
∼2 km grid is subsampled to 0.04◦ . At the time of evaluation, EURADCLIM was only available until
the end of 2023.

A.6.3. JMA Radar-AMeDAS

JMA Radar-AMeDAS provides calibrated observations over Japan (Makihara, 1996). Although JMA
issues 1-hour accumulations at 30-minute intervals, we retain only the non-overlapping top-of-the-hour
analyses. The native ∼1 km grid is subsampled to 0.05◦ .

A.6.4. Rain gauges

Rain gauge data over 2018–2023 was downloaded from Synoptic’s6 derived precipitation service,
which aggregates multi-network surface observations (including national meteorological services
and citizen weather station networks) and accumulates measurements to 1-hour intervals. Because
multi-network station archives include short-lived deployments, co-located duplicate feeds, event-only
reporting sensors (which transmit only when precipitation occurs and omit dry hours), and stations
with misconfigured metadata coordinates, we apply five quality-control filters defined strictly on
the station metadata and ground-truth observation counts (starting from 46,298 stations with valid
coordinates):

1. Minimum positive and negative event counts: At least 50 positive (≥ 1 mm/h) and at least 50
   negative (< 1 mm/h) hourly observations (37,718 stations retained), ensuring sufficient sample
   size for per-station CSI and excluding dry-locked or purely event-triggered gauges.
  6 https://synopticdata.com/




                                                                                                        30

## Page 31

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



2. Land and island mask: Located on or within 0.10◦ (∼10 km, to accommodate coastal stations and
   rounded coordinates) of Natural Earth7 10m land or minor-island polygons, and excluding (0, 0)
   placeholder coordinates (37,674 stations retained; 44 open-ocean/mislocated stations removed,
   such as amateur stations with sign-flipped longitudes).
3. Coordinate deduplication: For co-located station feeds sharing identical coordinates rounded to
   0.001◦ (∼100 m), only the single station feed with the largest number of valid hourly observations
   is retained (37,485 stations retained; 189 duplicate feeds removed).
4. Minimum record length: At least 750 valid hourly measurements (> 1 month of observations;
   37,009 stations retained; 476 short-lived stations removed).
5. Conservative upper bound on wet-hour fraction: At most 50% of valid hourly observations
   exceeding the 1 mm/h threshold ( 𝑁pos / 𝑁valid ≤ 0.50; 36,678 stations retained; 331 gauges that
   report primarily during wet periods removed).

For the 4 mm/h per-station CSI cumulative distribution function (Figure A.10.5c), applying the same
sample-size and wet-fraction criteria at the 4 mm/h threshold (≥ 50 positive, ≥ 50 negative, and
≤ 50% positive fraction at 4 mm/h) retains 26,957 stations.


A.7. Global Precipitation Distributions and PARDIG-NRT–PARDIG-LR Consistency

A.7.1. Overlap Period Consistency (2016–2023)

To compare global hourly precipitation distributions across PARDIG-NRT, PARDIG-LR, and the external
baselines over their shared 2016–2023 period, we sample 400 hourly timestamps uniformly at random
across 2016–2023 over 85◦ S–85◦ N (∼99.6% of Earth’s surface area, avoiding polar-cap missing values
in IMERG). All summary statistics, percentiles ( 𝑝90 – 𝑝99.999 ), and distribution curves weight grid cells
by cos(latitude) so that values represent fractions of surface area rather than raw grid-cell counts.
Table A.7.1 reports the resulting summary statistics and upper-tail percentiles, and Figure A.7.1
compares the unconditional exceedance probability 𝑃 ( 𝑋 ≥ 𝑥 ) alongside the rainy-cell (≥ 0.1 mm/h)
PDF and CDF.
    Distributional agreement between PARDIG-NRT and PARDIG-LR. The two variants show close
agreement across all summary statistics (Table A.7.1): area-weighted global mean precipitation
rates differ by less than 2%, area-weighted rainy percentages are within one percentage point, and
upper-tail percentiles align tightly through 𝑝99.999 . As shown in Figure A.7.1, the exceedance, PDF,
and CDF curves overlap closely from light rain (0.1 mm/h) through extreme convective intensities
(> 50 mm/h), confirming that the two variants map disparate input streams into closely aligned
precipitation distributions.
    Comparison with other precipitation products. Across product families (Table A.7.1 and
Figure A.7.1), ERA5 and HRES predict rain (≥ 0.1 mm/h) over 17–18% of global area, more than
double PARDIG (6.5–7.4%) and well above MSWEP-GC and IMERG (9.6–11.1%), and concentrate
83–84% of rainy area below 1 mm/h (Figure A.7.1c), reflecting the well-known NWP drizzle bias.
In the upper tail (Figure A.7.1a,b), PARDIG retains the heaviest extremes ( 𝑝99.999 ≈ 57–59 mm/h),
followed by MSWEP-GC (46 mm/h), IMERG (34–37 mm/h), and the ECMWF models (23–35 mm/h).

A.7.2. Multi-Decadal Homogeneity and Observing-System Evolution (2001–2025)

While PARDIG-LR and PARDIG-NRT match closely across their 2016–2023 overlap (Table A.7.1),
extending precipitation records across multiple decades spans major changes in the global observing
  7 https://www.naturalearthdata.com/




                                                                                                        31

## Page 32

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.7.1 | Global hourly precipitation distributions (2016–2023). Area-weighted distribu-
tions across 85◦ S–85◦ N for PARDIG-NRT, PARDIG-LR, and baselines: (a) unconditional exceedance
probability 𝑃 ( 𝑋 ≥ 𝑥 ), and (b) probability density function (PDF) and (c) cumulative distribution
function (CDF) conditioned on rainy cells (≥ 0.1 mm/h). Summary statistics and percentiles are given
in Table A.7.1.

Table A.7.1 | Area-weighted global precipitation distribution statistics and percentiles (2016–
2023 record, 1h accumulation). All statistics, rainy percentages (≥ 0.1 mm/h), and percentiles
( 𝑝90 – 𝑝99.999 ) are cos(lat) area-weighted across 85◦ S–85◦ N; rates in mm/h.

              Product         Mean      Std     Rainy %      𝑝90    𝑝95     𝑝99    𝑝99.9   𝑝99.99 𝑝99.999
              PARDIG-NRT 0.108 0.874              7.4%      0.00 0.37 2.55 11.39           32.36        58.9
              PARDIG-LR 0.106 0.866               6.5%      0.00 0.32 2.60 12.00           30.14        57.0
              IMERG Final 0.114 0.714            10.2%      0.10 0.45 2.70 9.60            21.50        34.0
              IMERG Early 0.117 0.735            11.1%      0.10 0.50 2.80 9.80            22.39        36.7
              MSWEP-GC 0.121 0.871                9.6%      0.09 0.40 2.81 12.42           27.39        45.8
              ERA5        0.123 0.484            18.2%      0.24 0.60 2.05 5.87            13.61        22.6
              HRES        0.124 0.560            16.9%      0.23 0.57 2.18 6.77            16.84        34.8


system, including expanding passive microwave constellations, geostationary imager replacements,
and the 2014 transition from TRMM to GPM. Maintaining long-term homogeneity across these
transitions is a well-documented challenge across satellite and reanalysis products (Sun et al., 2018;
Portier et al., 2025). Figure A.7.2 evaluates all seven products over complete calendar years from 2001
to 2025 quasi-globally (60◦ S–60◦ N) and over land, sampling 400 shared seasonally and diurnally
stratified hourly slots per year (cos(lat) area-weighted) relative to each product’s 2016–2023 mean.
    ERA5, IMERG V07 (both Final and Early), PARDIG-NRT, and HRES maintain stable annual means
throughout their examined records—spanning the full multi-decadal period back to 2001 for ERA5
and IMERG V07, and 2016–2025 for PARDIG-NRT and HRES. In IMERG V07, this multi-decadal
stability reflects explicit inter-sensor calibration across the TRMM and GPM eras alongside distribution-
restoration of morphed fields via SHARPEN (Tan et al., 2021; Huffman et al., 2023, 2024), with
IMERG Final additionally applying monthly GPCC rain-gauge scaling over land.
   By contrast, MSWEP-GC and PARDIG-LR exhibit clear shifts in the earlier part of the record.
MSWEP-GC is 7–10% lower across 2001–2013 both quasi-globally and over land before stepping
upward across 2014–2015, a GPM-era input transition shift that is explicitly documented in the
MSWEP V3 release notes (Wang et al., 2026; GloH2O, 2026). PARDIG-LR remains broadly stationary
from 2008 through 2023, with its 2008–2013 average within 1% of the 2016–2023 mean and no


                                                                                                               32

## Page 33

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.7.2 | Multi-decadal precipitation stability across satellite eras (2001–2025). Annual
mean precipitation anomalies (±1 standard error of the mean across 400 shared seasonally and
diurnally stratified hourly slots per complete year, cos(lat) area-weighted) relative to each product’s
2016–2023 overlap mean: (a) Quasi-global (60◦ S–60◦ N) and (b) Land (60◦ S–60◦ N). While ERA5,
IMERG V07, PARDIG-NRT, and HRES remain broadly stable across their records, PARDIG-LR (prior
to 2008) and MSWEP-GC (prior to 2015) substantially underestimate early-period means relative to
2016–2023.


discontinuity at the 2014 start of its GPM training record. Prior to 2008, however, the PARDIG-LR
mean is 13% lower quasi-globally (17% over land) during 2001–2005 before ramping to its stationary
level across 2006–2008. PARDIG-LR applies no explicit cross-era homogenization, and we hypothesize
that this pre-2008 underestimation primarily reflects the sparser passive microwave coverage and older
geostationary sensors of the early 2000s (alongside, as an additional factor, training and calibrating
the model on the post-2014 GPM era). Multi-decadal trend analyses should therefore account for
these observing-system transitions, particularly prior to 2008 in PARDIG-LR and 2015 in MSWEP-GC.


A.8. Physical Consistency: Diurnal and Seasonal Cycles
Figure A.8.1 evaluates whether PARDIG reproduces known physical patterns of precipitation variability,
namely the diurnal cycle (driven by solar heating and land-sea contrasts) and the seasonal cycle
(driven by large-scale circulation and monsoon dynamics), across six climatologically distinct regions.
    Regions with radar ground truth. Over the US Great Plains, PARDIG correctly reproduces
the well-documented nocturnal convective peak (∼3–9 UTC, corresponding to late evening through
early morning local time), driven by the nocturnal low-level jet and eastward-propagating mesoscale
convective systems (Higgins et al., 1997; Carbone and Tuttle, 2008), closely tracking the MRMS radar
observations. IMERG Final and MSWEP-GC show a similar phase and amplitude, whereas ERA5 misses
the early-night buildup (2–6 UTC) and overpredicts daytime rates, reflecting known diurnal-cycle
biases in models with parameterized convection (Bechtold et al., 2014; Covey et al., 2016). Over the
European Alps, MSWEP-GC (supervised on EURADCLIM) closely tracks EURADCLIM in diurnal phase
and amplitude; PARDIG and IMERG Final capture the timing of the late-afternoon peak (whereas
ERA5 peaks 2–3 hours early) but overestimate its amplitude, with PARDIG underpredicting nighttime
and early-morning rates. In the normalized seasonal cycle, IMERG Final, MSWEP-GC, and ERA5
closely match EURADCLIM across all months, whereas PARDIG exhibits an exaggerated seasonal
amplitude, underestimating wintertime precipitation relative to summertime precipitation. While the
cause of this winter-to-summer imbalance remains to be verified, one hypothesis is that GPM DPR’s


                                                                                                        33

## Page 34

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.8.1 | Physical consistency across diurnal and seasonal precipitation cycles. Evaluation of
normalized diurnal cycles (middle column, hourly mean rate divided by regional mean) and seasonal
cycles (right column, monthly mean rate divided by regional mean) across six climatologically diverse
regions. Left column shows the locator map for each region (red boxes for custom regional domains
a–c; red polygons for IPCC AR6 reference regions d–f (Iturbide et al., 2020)): (a) US Great Plains
(evaluated against MRMS radar ground truth), (b) European Alps (evaluated against EURADCLIM
radar ground truth), (c) Kyushu, Japan (evaluated against JMA Radar-AMeDAS radar ground truth),
and three AR6 regions without dense radar ground truth: (d) South American Monsoon (SAM), (e)
Central Africa (CAF), and (f) South Asia (SAS). Curves show radar ground truth (solid black, where
available), PARDIG-NRT (solid blue), IMERG Final V07 (dashed green), MSWEP-GC (dashed brown),
and ERA5 (dashed red). Dashed horizontal lines mark the normalized regional mean rate (1.0).


                                                                                                       34

## Page 35

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



reduced sensitivity to snowfall (Chase et al., 2022) in the GPM CORRA training targets may cause
PARDIG to underpredict alpine winter precipitation. Over Kyushu, all products reproduce the East
Asian monsoon seasonality (June–July Baiu peak, August dip, and September typhoon peak), and
PARDIG and IMERG Final closely match JMA Radar-AMeDAS’s diurnal cycle (peaking near 23 UTC),
whereas ERA5 and MSWEP-GC exhibit an exaggerated afternoon peak around 06 UTC.
    AR6 regions without radar ground truth. We complement the radar-evaluated regions with
three tropical and subtropical IPCC AR6 regions (Iturbide et al., 2020) that exhibit well-documented
precipitation regimes but lack the dense radar networks needed for direct verification: the South
American Monsoon (SAM), Central Africa (CAF), and South Asia (SAS). These regions are important
because they are home to billions of people, represent a large fraction of the global precipitation
budget and are precisely where satellite-based estimates are most relied upon.
   Across all three regions, the seasonal cycle is consistently well captured by all products: the SAM
wet season (October–March), the bimodal Central African seasonality (Nicholson, 2018), and the
South Asian monsoon peak (June–September) are all reproduced with close agreement in both phase
and amplitude.
    The diurnal cycle shows a consistent ordering across all three regions. ERA5 produces an early
and strongly amplified afternoon peak, consistent with its known tendency to trigger parameterized
convection prematurely over land. PARDIG-NRT peaks roughly 1 hour later than ERA5 and 1–2 hours
earlier than IMERG Final, with an intermediate amplitude between the sharper ERA5 signal and the
broader, more muted IMERG Final and MSWEP-GC curves.


A.9. Zonal-Mean Precipitation Climatology
To assess whether PARDIG reproduces the expected meridional structure of global precipitation,
Figure A.9.1 presents zonal-mean precipitation profiles as a continuous function of latitude for
PARDIG-NRT, PARDIG-LR, MSWEP-GC, IMERG Final, IMERG Early, ERA5, and HRES over 2,920
shared days (2016–2023). All products are regridded to a common 1° grid and averaged zonally
across all longitudes (panel a) and across land-only grid cells (panel b, using GPCC gauge coverage
to define the land mask).
    All evaluated products agree closely on the latitudinal positions of the major global circulation
features: the Intertropical Convergence Zone (ITCZ) maximum near 6–8°N, the secondary Southern
Hemisphere tropical peak near 5°S, the subtropical dry zones near ±20–25°, and the secondary mid-
latitude storm-track peaks near ±40°. Across the tropics and subtropics (40°S–40°N), PARDIG-NRT
tracks IMERG, ERA5, and HRES closely in both the global and land-only profiles, while MSWEP-GC
estimates higher rates at both the ITCZ and Southern Hemisphere tropical peaks globally (panel a).
Over equatorial land (panel b), PARDIG-NRT, IMERG, ERA5, and HRES peak closely together around
0.27–0.29 mm/h, with MSWEP-GC slightly higher and PARDIG-LR somewhat lower (∼0.25 mm/h), a
difference that is much smaller in the ocean-dominated global profile.
    Poleward of the mid-latitude storm tracks (∼50°), the products stratify into three distinct groups
across both panels: ERA5 and HRES maintain the highest high-latitude precipitation rates, MSWEP-
GC, IMERG Final, and IMERG Early occupy an intermediate range, and PARDIG-NRT and PARDIG-LR
estimate the lowest mean rates toward the poles. In the land-only profile between 40°S and 60°S
(panel b), the curves are noticeably noisier and show sharp spikes (particularly in ERA5 and HRES)
because the vast majority of this latitude belt is ocean, leaving only a small number of land grid cells
per latitude band across southern South America, Tasmania, and New Zealand.
   While the exact causes of the lower PARDIG values poleward of ∼50° are uncertain, we hypothesize


                                                                                                        35

## Page 36

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



several plausible contributing factors across two distinct latitude bands. Within the high-latitude
portion of the GPM training domain (∼50–67°), geostationary satellites observe at increasingly
oblique viewing angles, reducing the information content of the infrared imagery, and, as discussed in
Appendix A.8, GPM DPR’s reduced sensitivity to light rain and frozen hydrometeors may cause PARDIG
to underestimate high-latitude precipitation and snowfall. Poleward of ∼67°, the GPM DPR training
target is absent, meaning PARDIG must extrapolate into polar regions without direct supervision
while relying on degraded inputs, and any underestimation learned within ∼50–67° would carry
over into this extrapolation regime. At the same time, the substantial gap between the ECMWF
models (ERA5/HRES) and both IMERG and MSWEP-GC across most high latitudes underscores that
existing reference and operational baselines also disagree in these regions, where rigorous evaluation
is challenging.




Figure A.9.1 | Zonal-mean precipitation profiles across latitudes for PARDIG-NRT, PARDIG-LR,
MSWEP-GC, IMERG Final, IMERG Early, ERA5, and HRES, computed over 2,920 shared days (2016–
2023). (a) Global zonal mean across all longitudes. (b) Land-only zonal mean, masked using GPCC
gauge coverage at 1° resolution. All products are regridded to the common 1° GPCC grid before zonal
averaging.


A.10. Additional Evaluation Metrics
This section extends the main-text verification (Section 3) with additional categorical and spatial
metrics across the three radar networks (MRMS over CONUS, EURADCLIM over Europe, and JMA
Radar-AMeDAS over Japan), extreme-event case studies, and global surface stations. For the multi-
year hourly radar evaluations, Figure A.10.1 summarizes CSI, F1 score, SEDI, and frequency bias
across the three radar domains, with PARDIG-LR included alongside PARDIG-NRT and the external
baselines.


A.10.1. CSI with PARDIG-LR

Figure A.10.1(a1–a3) presents the Critical Success Index across precipitation thresholds for all
seven products, replicating the main-text evaluation (Figure 2) with the addition of the PARDIG-LR
companion dataset, and Table A.10.1 reports numerical CSI values at selected thresholds. Across all
three radar domains, PARDIG-LR exhibits high skill that closely tracks PARDIG-NRT, outperforming


                                                                                                       36

## Page 37

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.10.1 | Additional categorical verification metrics vs precipitation threshold across
independent radar networks: MRMS (CONUS, column 1), EURADCLIM (Europe, column 2), and
JMA Radar-AMeDAS (Japan, column 3). (a1–a3) Critical Success Index (CSI), including the PARDIG-
LR companion dataset (numerical values in Table A.10.1). (b1–b3) F1 Score (harmonic mean of
precision and recall; paired precision and recall values in Table A.10.2). (c1–c3) Symmetric Extremal
Dependence Index (SEDI). (d1–d3) Frequency Bias (FBIAS = 1 dashed line indicates unbiased
frequency).




                                                                                                       37

## Page 38

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



all external baselines (MSWEP-GC, IMERG Final, IMERG Early, ERA5, and HRES) at every hourly
threshold.
Table A.10.1 | CSI at selected precipitation thresholds across independent radar networks.
Evaluations for hourly accumulations over the respective multi-year records against MRMS (CONUS),
EURADCLIM (Europe), and JMA Radar-AMeDAS (Japan). Best values per column in bold.

         Product       0.2 mm/h 1 mm/h 4 mm/h 7 mm/h 15 mm/h 25 mm/h 50 mm/h
         (a) MRMS (CONUS)
         PARDIG-NRT       0.53          0.48        0.37        0.29         0.21          0.12        0.03
         PARDIG-LR        0.52          0.48        0.35        0.26         0.17          0.10        0.02
         IMERG Final      0.38          0.38        0.26        0.16         0.06          0.01        0.00
         IMERG Early      0.36          0.34        0.22        0.13         0.05          0.01        0.00
         MSWEP-GC         0.46          0.43        0.29        0.20         0.08          0.03        0.00
         ERA5             0.34          0.28        0.10        0.04         0.00          0.00        0.00
         HRES             0.36          0.30        0.13        0.06         0.01          0.01        0.00
         (b) EURADCLIM (Europe)
         PARDIG-NRT       0.46          0.34        0.20        0.14         0.08          0.04        0.01
         PARDIG-LR        0.45          0.33        0.19        0.12         0.06          0.03        0.01
         IMERG Final      0.34          0.26        0.13        0.07         0.02          0.00        0.00
         IMERG Early      0.32          0.24        0.11        0.06         0.02          0.00        0.00
         MSWEP-GC         0.39          0.28        0.13        0.06         0.02          0.00        0.00
         ERA5             0.33          0.20        0.03        0.01         0.00          0.00        0.00
         HRES             0.34          0.21        0.06        0.02         0.00          0.00        0.00
         (c) JMA Radar-AMeDAS (Japan)
         PARDIG-NRT       0.55          0.51        0.38        0.30         0.17          0.12        0.04
         PARDIG-LR        0.52          0.49        0.37        0.29         0.16          0.10        0.03
         IMERG Final      0.40          0.37        0.29        0.22         0.09          0.04        0.00
         IMERG Early      0.38          0.34        0.26        0.19         0.08          0.03        0.00
         MSWEP-GC         0.44          0.38        0.27        0.19         0.07          0.03        0.00
         ERA5             0.39          0.31        0.14        0.07         0.01          0.00        0.00
         HRES             0.40          0.33        0.17        0.10         0.03          0.01        0.00



A.10.2. F1 Score, Precision, and Recall

The F1 score is the harmonic mean of precision (TP/(TP + FP)) and recall (TP/(TP + FN)):

                                                         2 TP
                                             F1 =                  .                                          (A.10.1)
                                                    2 TP + FP + FN
Because achieving a high F1 requires both high precision and high recall, it penalizes products that
achieve high precision by underforecasting, or high recall by overforecasting.
    Figure A.10.1(b1–b3) displays F1 across thresholds. PARDIG-NRT achieves the highest F1 at every
threshold across all three radar networks, with substantial margins over IMERG Final (e.g., +0.13 at
4 mm/h and +0.19 at 25 mm/h against MRMS). Table A.10.2 decomposes performance at selected
thresholds into paired precision/recall values: for instance, against EURADCLIM at 4 mm/h, IMERG
Final achieves 0.21 / 0.26 (precision/recall) while PARDIG-NRT reaches 0.34 / 0.32, improving both
detection completeness and prediction accuracy simultaneously.




                                                                                                                    38

## Page 39

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



Table A.10.2 | Precision / Recall at selected precipitation thresholds across independent radar
networks. Values formatted as Precision / Recall for MRMS (CONUS), EURADCLIM (Europe), and
JMA Radar-AMeDAS (Japan). Best F1 per column in bold.

        Product       0.2 mm/h      1 mm/h        4 mm/h        7 mm/h       15 mm/h      25 mm/h       50 mm/h
        (a) MRMS (CONUS)
        PARDIG-NRT 0.71 / 0.69 0.67 / 0.63 0.52 / 0.57 0.44 / 0.47 0.37 / 0.33 0.24 / 0.20 0.06 / 0.06
        PARDIG-LR 0.71 / 0.67 0.65 / 0.64 0.48 / 0.56 0.38 / 0.45 0.29 / 0.30 0.19 / 0.18 0.05 / 0.06
        IMERG Final 0.54 / 0.58 0.54 / 0.56 0.39 / 0.44 0.29 / 0.27 0.19 / 0.07 0.11 / 0.02 0.03 / 0.00
        IMERG Early 0.52 / 0.55 0.50 / 0.51 0.34 / 0.38 0.24 / 0.23 0.14 / 0.07 0.08 / 0.02 0.01 / 0.00
        MSWEP-GC 0.60 / 0.67 0.59 / 0.61 0.44 / 0.47 0.34 / 0.31 0.25 / 0.11 0.16 / 0.03 0.03 / 0.00
        ERA5        0.42 / 0.66 0.42 / 0.45 0.26 / 0.14 0.17 / 0.04 0.11 / 0.00 0.08 / 0.00     —
        HRES        0.45 / 0.65 0.45 / 0.47 0.29 / 0.20 0.19 / 0.09 0.10 / 0.02 0.08 / 0.01 0.03 / 0.00
        (b) EURADCLIM (Europe)
        PARDIG-NRT 0.68 / 0.60 0.51 / 0.50 0.34 / 0.32 0.25 / 0.24 0.19 / 0.13 0.15 / 0.05 0.08 / 0.01
        PARDIG-LR 0.67 / 0.57 0.49 / 0.51 0.32 / 0.31 0.22 / 0.23 0.13 / 0.11 0.11 / 0.04 0.07 / 0.01
        IMERG Final 0.50 / 0.52 0.37 / 0.47 0.21 / 0.26 0.13 / 0.13 0.06 / 0.02 0.04 / 0.00 0.01 / 0.00
        IMERG Early 0.47 / 0.50 0.34 / 0.44 0.18 / 0.24 0.11 / 0.12 0.04 / 0.02 0.02 / 0.00 0.00 / 0.00
        MSWEP-GC 0.51 / 0.63 0.44 / 0.44 0.29 / 0.18 0.20 / 0.09 0.10 / 0.02 0.06 / 0.00 0.02 / 0.00
        ERA5        0.41 / 0.63 0.32 / 0.34 0.19 / 0.04 0.12 / 0.01 0.02 / 0.00 0.00 / 0.00     —
        HRES        0.42 / 0.62 0.33 / 0.39 0.19 / 0.08 0.12 / 0.02 0.04 / 0.00 0.02 / 0.00 0.00 / 0.00
        (c) JMA Radar-AMeDAS (Japan)
        PARDIG-NRT 0.80 / 0.64 0.68 / 0.67 0.61 / 0.50 0.52 / 0.41 0.31 / 0.28 0.21 / 0.23 0.06 / 0.13
        PARDIG-LR 0.78 / 0.61 0.65 / 0.67 0.58 / 0.51 0.48 / 0.43 0.25 / 0.29 0.16 / 0.20 0.04 / 0.10
        IMERG Final 0.60 / 0.55 0.52 / 0.56 0.48 / 0.42 0.42 / 0.31 0.22 / 0.14 0.11 / 0.05 0.06 / 0.00
        IMERG Early 0.58 / 0.53 0.48 / 0.53 0.44 / 0.38 0.38 / 0.28 0.18 / 0.12 0.09 / 0.04 0.02 / 0.00
        MSWEP-GC 0.65 / 0.58 0.55 / 0.55 0.46 / 0.40 0.36 / 0.29 0.17 / 0.12 0.08 / 0.04 0.01 / 0.00
        ERA5        0.51 / 0.64 0.45 / 0.49 0.35 / 0.19 0.27 / 0.08 0.14 / 0.02 0.13 / 0.00     —
        HRES        0.53 / 0.62 0.48 / 0.51 0.38 / 0.24 0.29 / 0.13 0.14 / 0.04 0.08 / 0.02 0.01 / 0.00


A.10.3. SEDI

The Symmetric Extremal Dependence Index (SEDI) (Ferro and Stephenson, 2011) assesses perfor-
mance for rare and extreme events without the base-rate degeneracy that causes standard scores
(such as CSI or Heidke Skill Score) to approach zero as the event frequency tends to zero:
                                          ln 𝐹 − ln 𝐻 − ln(1 − 𝐹 ) + ln(1 − 𝐻 )
                                SEDI =                                          ,                                 (A.10.2)
                                          ln 𝐹 + ln 𝐻 + ln(1 − 𝐹 ) + ln(1 − 𝐻 )
where 𝐻 = TP/(TP+FN) is the hit rate and 𝐹 = FP/(FP+TN) is the false alarm rate. A perfect prediction
yields SEDI = 1, random forecasting yields SEDI = 0, and negative values indicate performance worse
than random chance.
   Figure A.10.1(c1–c3) shows SEDI as a function of threshold. Both PARDIG-NRT and PARDIG-LR
maintain high extremal skill (SEDI > 0.55–0.8) across the full threshold spectrum up to 25 mm/h,
demonstrating robust capability in capturing intense precipitation events where baseline products
degrade significantly.


A.10.4. Frequency Bias

The Frequency Bias Index measures the ratio of estimated to observed event frequency:
                                                            TP + FP
                                                FBIAS =             ,                                             (A.10.3)
                                                            TP + FN

                                                                                                                        39

## Page 40

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



where FBIAS = 1 indicates an unbiased estimate of event frequency, values above 1 indicate overes-
timation (overforecasting precipitation occurrences), and values below 1 indicate underestimation
(missed precipitation).
    Figure A.10.1(d1–d3) shows frequency bias as a function of precipitation threshold. Both PARDIG-
NRT and PARDIG-LR maintain near-unity frequency bias (≈ 0.8–1.3) across the full threshold range
up to 25 mm/h over CONUS and Japan, and up to 7 mm/h over Europe (where they decline at heavier
rates but remain closer to unity than all baselines). In contrast, the numerical weather prediction
models (ERA5 and HRES) overestimate frequency at the lowest threshold (0.2 mm/h) and exhibit
severe underestimation at higher rain rates, with frequency bias dropping rapidly toward zero beyond
5 mm/h. MSWEP-GC and both IMERG variants (Early and Final) are less biased at light-to-moderate
rain rates before progressively underforecasting at heavy intensities (≥ 15 mm/h).


A.10.5. Case Study Verification and Additional Events with PARDIG-LR and MSWEP-GC

Figure A.10.2 presents two additional extreme precipitation case studies from the 2016–2023 overlap
period where PARDIG-NRT, PARDIG-LR, IMERG Final, and MSWEP-GC are all available: (a) the
Storm Ciarán extratropical frontal rainband over northwestern Europe (November 2023, 3h mean
rate, evaluated against EURADCLIM) and (b) Hurricane Harvey’s stalling rainbands over southeast
Texas (August 2017, 3h mean rate, evaluated against MRMS). Visually, both PARDIG variants capture
similar synoptic and mesoscale rainband geometry, with PARDIG-NRT exhibiting finer small-scale
spatial detail. During Storm Ciarán, both reconstruct a coherent frontal rainband and wrap-around
occlusion without the cross-track swath striping visible in IMERG Final, and during Hurricane Harvey
both resolve sharp coastal feeder bands; MSWEP-GC also captures the broad rainband structure in
both events, though with noticeable pixel-level speckling across the precipitation shield.
    Table A.10.3 reports the event-level CSI across all 8 sequential time steps for the three main-text
case studies (Figure 4) alongside the two events in Figure A.10.2. In Storm Ciarán, PARDIG-NRT leads
at 0.2–1 mm/h while MSWEP-GC is highest at 4–7 mm/h; in Hurricane Harvey, both PARDIG-NRT
and PARDIG-LR lead across 0.2–4 mm/h (and PARDIG-LR at 7 mm/h), while MSWEP-GC achieves the
highest CSI in the heaviest core (15–25 mm/h).
Note: CSI values across events with different accumulation windows are not directly comparable,
because the same mean-rate threshold corresponds to different total accumulations and therefore
different climatological rarities. For example, a 6-hour mean rate of 25 mm/h implies a 150 mm total
over the window, an event that is rarer than a 1-hour total of 25 mm. Consequently, the rapid decline
of CSI at high thresholds for the 3h and 6h events partly reflects the increasing rarity of extreme
mean rates at longer accumulation windows.


A.10.6. Fractions Skill Score (FSS)

Grid-point categorical metrics such as CSI, F1 , and SEDI evaluate exact cell-by-cell correspondence and
can penalize high-resolution precipitation fields twice when small spatial displacements occur (once
as a false alarm and once as a missed event). To evaluate spatial skill across relaxed neighborhood
tolerances, we compute the Fractions Skill Score (FSS) (Roberts and Lean, 2008). For a given
precipitation threshold and square spatial neighborhood of width 𝑠, let 𝑓 𝑝 ( 𝑥, 𝑦 ) and 𝑓𝑜 ( 𝑥, 𝑦 ) denote
the fraction of grid cells within the 𝑠 × 𝑠 window centered at ( 𝑥, 𝑦 ) where predicted and observed
precipitation exceed the threshold. FSS compares the mean squared error of these neighborhood




                                                                                                        40

## Page 41

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.10.2 | Additional case studies comparing PARDIG-NRT, PARDIG-LR, IMERG Final, and
MSWEP-GC. Sequential 8-step progressions (3h mean rate) for (a) Storm Ciarán frontal rainband
over northwestern Europe (1–2 November 2023, EURADCLIM) and (b) Hurricane Harvey extreme
rainbands over southeast Texas (26–27 August 2017, MRMS). Rows display gauge-adjusted radar
ground truth (top, bold frame), PARDIG-NRT (second row), PARDIG-LR (third row), IMERG Final
V07 (fourth row), and MSWEP-GC (bottom row) in mm/h at their native spatial resolutions. Column
headers denote accumulation interval start times in UTC ([ 𝑡, 𝑡 + Δ𝑡 )); light grey shading in the ground-
truth panels indicates regions outside radar coverage. Numerical CSI verification across thresholds is
detailed in Table A.10.3.


                                                                                                        41

## Page 42

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



Table A.10.3 | Critical Success Index (CSI) for extreme precipitation case studies. Evaluated across
all 8 sequential time steps for each event against independent radar composites (Appendix A.6); “–”
indicates thresholds not exceeded in either the radar observations or the product estimates during
the event.

Event                                 Product          Accum 0.2 mm/h 1 mm/h 4 mm/h 7 mm/h 15 mm/h 25 mm/h
Texas July 2025 (MRMS)                PARDIG-NRT         1h          0.68         0.65           0.50   0.37   0.29     0.10
                                      IMERG Final        1h          0.51         0.50           0.38   0.25   0.08     0.02
Slovenia Aug 2023 (EURADCLIM)         PARDIG-NRT         3h          0.86         0.67           0.38   0.22   0.08     0.06
                                      IMERG Final        3h          0.78         0.56           0.32   0.16   0.03     0.00
Japan Aug 2024 (JMA Radar-AMeDAS) PARDIG-NRT             6h          0.79         0.64           0.46   0.38   0.12     0.00
                                  IMERG Final            6h          0.73         0.56           0.43   0.36   0.09     0.00
Storm Ciarán Nov 2023 (EURADCLIM) PARDIG-NRT             3h          0.74         0.52           0.06   0.00    –        –
                                  PARDIG-LR              3h          0.69         0.48           0.07   0.01    –        –
                                  IMERG Final            3h          0.68         0.43           0.07   0.01    –        –
                                  MSWEP-GC               3h          0.71         0.49           0.10   0.02    –        –
Hurricane Harvey Aug 2017 (MRMS)      PARDIG-NRT         3h          0.80         0.73           0.59   0.41   0.21     0.14
                                      PARDIG-LR          3h          0.80         0.73           0.60   0.45   0.25     0.15
                                      IMERG Final        3h          0.76         0.66           0.50   0.39   0.21     0.05
                                      MSWEP-GC           3h          0.77         0.67           0.51   0.42   0.26     0.19



fractions against a worst-case reference:
                                                   1 Í
                                                                                            2
                                                               𝑓 𝑝 ( 𝑥, 𝑦 ) − 𝑓𝑜 ( 𝑥, 𝑦 )
                                FSS( 𝑠) = 1 − 1 Í                                                                     (A.10.4)
                                                   𝑁     𝑥,𝑦
                                                                                                ,
                                                  𝑁    𝑥,𝑦     𝑓 𝑝 ( 𝑥, 𝑦 ) 2 + 𝑓𝑜 ( 𝑥, 𝑦 ) 2

ranging from 0 (complete mismatch) to 1 (perfect neighborhood agreement), with FSS ≈ 0.5 + 𝑓¯𝑜 /2 ≈
0.5 (where 𝑓¯𝑜 is the domain-wide wet-pixel fraction) commonly used as a rough reference for useful
spatial skill (Roberts and Lean, 2008).
    Figure A.10.3 presents FSS across precipitation thresholds (0.2–25 mm/h) for three neighborhood
scales: 0.25◦ (∼25 km), 0.5◦ (∼50 km), and 1◦ (∼100 km). Across all three radar networks and spatial
scales, PARDIG-NRT and PARDIG-LR outperform every baseline across nearly all thresholds (with
only isolated ties at light-to-moderate rates at coarser scales). Relaxing the spatial tolerance up to 1◦
(∼100 km) also does not close the heavy-rain gap across CONUS, Europe, or Japan: over CONUS at
15 mm/h, for example, PARDIG-NRT reaches 0.55 at 0.25◦ and 0.70 at 1◦ , whereas MSWEP-GC (0.51)
and IMERG Final (0.37) remain substantially lower even at 1◦ (0.26 and 0.13 vs. 0.51 at 25 mm/h).
Thus, the baselines’ lower grid-point CSI at heavy rain rates is not merely a double-penalty artifact of
small spatial displacements.


A.10.7. Global Station-Level CSI Across Thresholds

Figure A.10.4 shows the corresponding per-station ΔCSI map between PARDIG-NRT and MSWEP-GC
at 1 mm/h across the same 36,678 stations as Figure 3. Importantly, station-based verification is
inherently biased against PARDIG in this comparison: because MSWEP V3 trains on and directly
assimilates observations from a large fraction of the global gauge network, evaluating at gauge
coordinates samples MSWEP-GC precisely where its local gauge corrections peak, whereas gauge-
free PARDIG treats station cells no differently from surrounding ungauged grid cells. Even on this
unfavorable footing, PARDIG-NRT outperforms MSWEP-GC at 65.4% of stations worldwide (14.7%
tied and 19.9% favoring MSWEP-GC; mean CSI 0.36 vs. 0.33). Consistent with Figure 3, the advantage

                                                                                                                               42

## Page 43

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.10.3 | Fractions Skill Score (FSS) vs precipitation threshold across spatial neighbor-
hood scales evaluated over 2016–2023 against MRMS (CONUS, column 1), EURADCLIM (Europe,
column 2), and JMA Radar-AMeDAS (Japan, column 3). (a1–a3) 0.25◦ neighborhood. (b1–b3) 0.5◦
neighborhood. (c1–c3) 1◦ neighborhood.




                                                                                                      43

## Page 44

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



is largest across the 2,841 stations in the tropical and subtropical belt (30◦ S–30◦ N), where PARDIG-
NRT outperforms MSWEP-GC at 92.5% of stations (vs. 2.1% for MSWEP-GC and 5.5% tied) with a
mean gain of +0.08 CSI points (0.36 vs. 0.27, +30% relative), compared with 63.2% of stations and
a mean gain of +0.02 CSI points (0.36 vs. 0.34, +6% relative) poleward of 30◦ .




Figure A.10.4 | Global station-level comparison between PARDIG-NRT and MSWEP-GC. Per-station
CSI difference (ΔCSI: PARDIG-NRT minus MSWEP-GC) across the same 36,678 quality-controlled
Synoptic surface rain-gauge stations worldwide (2018–2023) as Figure 3, evaluated at the 1 mm/h
hourly accumulation threshold. Blue circles indicate stations where PARDIG-NRT achieves higher
CSI; red circles indicate stations where MSWEP-GC achieves higher CSI (color scale clipped to
[−0.20, +0.20]). The inset histogram shows the distribution of per-station ΔCSI values across all
36,678 stations (with the neutral center bin | ΔCSI| < 0.01 shaded grey).

    Across the full hourly threshold range (0.2–25 mm/h), Figure A.10.5 and Table A.10.4 com-
pare station-averaged CSI (Figure A.10.5a) and per-station CSI cumulative distribution functions at
1 mm/h and 4 mm/h (Figure A.10.5b–c) across all seven products. Both PARDIG-NRT and PARDIG-LR
outperform every external baseline at every threshold, from moderate rain (mean CSI of 0.24 and
0.22 at 4 mm/h vs. 0.21 for MSWEP-GC and 0.17 for IMERG Final) out to heavy rates (0.06 and 0.05
at 25 mm/h vs. ≤ 0.02 for all baselines), even though MSWEP-GC directly uses gauge observations
overlapping this station network—giving it an inherent advantage over the other baselines. In the
per-station CDFs (Figure A.10.5b–c), the PARDIG-NRT and PARDIG-LR curves are shifted toward
higher CSI across nearly the entire station distribution, showing that the higher mean skill reflects
broad gains across stations rather than isolated outliers.




                                                                                                       44

## Page 45

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.10.5 | Global Synoptic station-level CSI across hourly precipitation thresholds (2018–
2023) for PARDIG-NRT, PARDIG-LR, IMERG Final, IMERG Early, MSWEP-GC, ERA5, and HRES.
(a) Station-averaged CSI vs. hourly precipitation threshold (0.2–25 mm/h) across 36,678 quality-
controlled stations (Section 3.1; numerical values in Table A.10.4). (b) Per-station CSI cumulative
distribution function (CDF) at 1 mm/h (36,678 stations). (c) Per-station CSI CDF at 4 mm/h (26,957
stations meeting the same quality-control criteria at the 4 mm/h threshold).




Table A.10.4 | Critical Success Index (CSI) across hourly precipitation thresholds at global
Synoptic surface stations. Evaluated across 36,678 quality-controlled stations worldwide (2018–
2023, 1-hour accumulation; Section 3.1). Best values per column in bold.

              Product         0.2 mm/h 1 mm/h 4 mm/h 7 mm/h 15 mm/h 25 mm/h
              PARDIG-NRT         0.38          0.36        0.24        0.17         0.10          0.06
              PARDIG-LR          0.37          0.35        0.22        0.15         0.08          0.05
              IMERG Final        0.29          0.28        0.17        0.10         0.03          0.00
              IMERG Early        0.28          0.25        0.15        0.08         0.02          0.00
              MSWEP-GC           0.36          0.33        0.21        0.13         0.05          0.02
              ERA5               0.28          0.23        0.08        0.02         0.00          0.00
              HRES               0.30          0.25        0.11        0.05         0.01          0.00




                                                                                                         45

## Page 46

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



A.11. Spatial Structure and Multi-Scale Variability
While standard categorical verification metrics (Appendix A.10) evaluate detection skill at individual
grid points and across intensity thresholds, they do not directly evaluate whether precipitation fields
exhibit physically realistic spatial coherence, multi-scale variance, and spatial gradients. Capturing
fine-scale structure is critical for hydrological applications, where localized runoff and streamflow
responses depend strongly on the spatial organization and peak sharpness of precipitation fields
(Cristiano et al., 2017).
   As an initial exploration of the spatial characteristics of PARDIG (which is also partially comple-
mented by the event-level case studies in Figure 4 and Figure A.10.2), we present two complementary
analyses:

1. Global Spherical Harmonic Spectral Analysis (Appendix A.11.1): Evaluates the variance power
   distribution across spatial scales globally, from planetary wavenumbers down to the grid-scale
   Nyquist limit ( 𝜆 ≈ 22 km), across all 2023 hourly fields.
2. Spatial Variogram Analysis over CONUS (Appendix A.11.2): Evaluates the spatial correlation
   structure and decorrelation scale directly against independent, high-resolution radar ground truth
   (MRMS) on a common grid, verifying whether fine-scale spatial variations reflect genuine physical
   structure.


A.11.1. Global Spectral Analysis

To evaluate the effective spatial resolution and multi-scale variance distribution of precipitation
products, we compute the global spherical harmonic power spectrum (SHPS) across all hourly
timesteps for 2023 on the common 0.1◦ global grid. Missing values at polar latitudes (where some
satellite products lack coverage) are filled with zeros prior to the spherical harmonic transform; this
has only a small effect on the spectrum given the low precipitation rates and small spherical area
of polar regions. Using standard spherical harmonic decomposition on the sphere (as used in, e.g.,
Price et al., 2025), any spherical scalar precipitation field 𝑃 ( 𝜃, 𝜙) is expanded into real orthonormal
spherical harmonics:
                                                 𝑙 max ∑︁
                                                 ∑︁     𝑙
                                     𝑃 ( 𝜃, 𝜙) =          𝑎𝑙,𝑚𝑌𝑙,𝑚 ( 𝜃, 𝜙) ,                      (A.11.1)
                                                     𝑙 =0 𝑚=− 𝑙

where 𝑙 is the total spherical harmonic degree (wavenumber), 𝑚 is the zonal wavenumber, and
𝑙 max = 1799 corresponds to the Nyquist truncation limit on the 0.1◦ grid (Δ𝑥 ≈ 11.1 km at the equator,
𝜆 Nyquist ≈ 22.2 km). The total power 𝐸 ( 𝑙 ) at degree 𝑙 is given by:

                                                        1 ∑︁
                                                           𝑙
                                              𝐸 ( 𝑙) =          | 𝑎𝑙,𝑚 | 2 ,                            (A.11.2)
                                                       4𝜋 𝑚=− 𝑙

where the approximate physical spatial wavelength corresponds to 𝜆 ≈ 2𝜋𝑅Earth /𝑙 ≈ 40,000 km/𝑙.
   Figure A.11.1 displays the time-averaged power spectrum 𝐸 ( 𝑙) from planetary wavelengths ( 𝜆 ≈
40,000 km, 𝑙 = 1) down to the Nyquist limit ( 𝜆 ≈ 22 km, 𝑙 = 1799).
    At synoptic scales (1000–5000 km), PARDIG, IMERG, and MSWEP-GC exhibit comparable spectral
power while HRES is consistently lower, whereas at mesoscale wavelengths (50–200 km), PARDIG-
NRT retains substantially more power than all external baselines (roughly 1.6–3× higher at 100 km).
PARDIG-LR tracks or slightly exceeds PARDIG-NRT down to ∼150–200 km before rolling off more
steeply below 100 km. Toward the shortest wavelengths (< 50 km), MSWEP-GC and IMERG flatten

                                                                                                              46

## Page 47

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.11.1 | Global precipitation spherical harmonic power spectrum for 2023. Spherical
harmonic total power 𝐸 ( 𝑙) in mm2 /h2 as a function of spherical harmonic degree 𝑙 (bottom axis)
and approximate physical spatial wavelength 𝜆 ≈ 40,000 km/𝑙 (top axis) on the global 0.1◦ grid for
PARDIG-NRT, PARDIG-LR, IMERG Final, IMERG Early, MSWEP-GC, and ECMWF HRES (ERA5 is
omitted because its native 0.25◦ grid truncates at 𝑙 = 719).


into high-wavenumber spectral shelves—possibly mirroring the pixel-scale speckling seen in Fig-
ure A.10.2—whereas PARDIG-NRT, PARDIG-LR, and HRES decay monotonically to the Nyquist limit.
Because power spectra alone cannot distinguish physical convective variance from model-generated
texture, Appendix A.11.2 evaluates spatial correlation directly against ground radar.


A.11.2. Spatial Variogram Analysis

Because spherical harmonic decomposition requires globally continuous fields on the sphere, the
spectral analysis in Appendix A.11.1 cannot directly incorporate regional ground radar; we therefore
pair it with a spatial semivariogram analysis over CONUS, providing two complementary perspectives
(both methodologically and in the spatial scales they cover) that allow direct comparison of fine-
scale correlation structure against MRMS ground truth. To compute the spatial semivariogram
𝛾 ( ℎ) = 12 𝔼[( 𝑃 (x) − 𝑃 (x + h)) 2 ] over the contiguous United States (CONUS), we use high-density,
gauge-adjusted MRMS radar data as a benchmark on the common 0.1◦ grid. We evaluate 𝛾 ( ℎ) across
200 randomly sampled hourly timestamps uniformly distributed across 2023, averaging zonal and
meridional semivariograms across lags of 1–50 grid points (∼10 km per 0.1◦ step, up to 500 km). To
ensure a fair comparison, all products are evaluated over the identical spatial domain defined by the
MRMS spatial quality mask, which retains 94,216 valid land grid points (62.8% of the 250 × 600
CONUS bounding box) by excluding ocean, coastal, and beam-blocked regions. We normalize each
time-averaged semivariogram by the product’s mean within-frame spatial variance Var( 𝑃 ) (computed
across valid pixels within each hourly frame first and then averaged over the 200 frames), 𝛾 ( ℎ)/Var( 𝑃 ),
to isolate spatial correlation structure from differences in total intensity. The decorrelation length
𝐿𝑑 is defined as the distance at which 𝛾 ( ℎ)/Var( 𝑃 ) = 0.9. Because the native MRMS product is
available at 0.01◦ (∼1 km), we coarsen it to 0.1◦ using two methods representing areal vs. point-scale

                                                                                                        47

## Page 48

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



references on the 0.1◦ grid: block-averaging (10 × 10 pixel means, representing grid-cell averages)
and subsampling (retaining every 10th pixel, preserving point-measurement variance).




Figure A.11.2 | Normalized spatial semivariogram over CONUS for 2023. Normalized semivariance
𝛾 ( ℎ)/Var( 𝑃 ) as a function of spatial lag distance ℎ (in km) evaluated across 200 random hourly
timestamps in 2023 on the common 0.1◦ grid. All products are evaluated over the identical spatial
domain defined by the MRMS radar quality mask (94,216 valid land pixels, 62.8% coverage). Mean
within-frame spatial variance Var( 𝑃 ) (mm2 /h2 ) for each product is indicated in the legend. Curves
that rise more steeply indicate shorter spatial correlation lengths (sharper spatial features), while
flatter curves indicate greater spatial smoothing.

     As shown in Figure A.11.2, the normalized semivariogram of PARDIG-NRT tracks block-averaged
MRMS more closely than any other product across mesoscale distances. Its decorrelation length
( 𝐿𝑑 = 240 km) is closer to the MRMS reference range (150–170 km) than that of any external baseline
(290–300 km for HRES and IMERG Final, and 330 km for MSWEP-GC, which exhibits the slowest
spatial decorrelation over CONUS despite its elevated sub-mesoscale spectral shelf), though it remains
smoother than radar at the shortest lags. PARDIG-LR is smoother at fine scales, overtaking the external
baselines beyond ∼55 km and converging with PARDIG-NRT around 200 km ( 𝐿𝑑 = 250 km).
    A common concern is that deep learning architectures inherently produce over-smoothed fields.
In atmospheric forecasting, this typically arises when deterministic models trained with regression
objectives (e.g., MSE) are forced toward the conditional mean of divergent trajectories at longer lead
times. PARDIG operates in a fundamentally different regime: as an estimation model conditioned on
concurrent observations, it does not face this trajectory-averaging pressure. More broadly, recent work
has demonstrated that deep learning models need not produce blurred outputs when appropriate
loss functions and architectures are employed (Ravuri et al., 2021; Kochkov et al., 2024; Price et al.,
2025). The spectral and variogram analyses above, partially complemented by the extreme-event
case studies (Figure 4 and Figure A.10.2), provide initial evidence that PARDIG preserves spatial
gradients and fine-scale variance closer to radar ground truth than existing gridded precipitation
products, while a more comprehensive characterization of spatial structure remains an important
direction for future work.


                                                                                                        48

## Page 49

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



A.12. Sub-Hourly Temporal Dynamics and Offset Consistency
While our primary evaluations focus on hourly accumulations to align with standard observational
benchmarks and gridded products, PARDIG natively estimates instantaneous precipitation rates at
15-minute intervals (HH:00, HH:15, HH:30, and HH:45 of each hour). A natural question for any
high-cadence retrieval system is whether the sub-hourly output captures genuine high-frequency
meteorological variability or whether successive frames are largely copies of one another. Here,
we evaluate the temporal dynamics of PARDIG-NRT against high-resolution ground radar (MRMS
Instantaneous Precipitation Rate) and IMERG Final (30-minute) over the contiguous United States
(CONUS), as the hourly baselines (MSWEP-GC, ERA5, and HRES) do not resolve sub-hourly intervals.


A.12.1. Temporal Lag Autocorrelation

To quantify temporal persistence and the rate of spatial pattern evolution, we compute the spatial
pattern correlation (Pearson 𝑟 ) between precipitation fields at successive time steps on the common
0.1◦ grid as a function of temporal lag, up to four hours (15 to 240 minutes). Figure A.12.1 compares
the resulting lag autocorrelation curves for PARDIG-NRT, MRMS Rate (10 × 10 block-averaged from
0.01◦ to 0.1◦ ), and IMERG Final over CONUS across 2023.




Figure A.12.1 | Precipitation field temporal autocorrelation at sub-hourly lags (CONUS, 2023).
Spatial pattern correlation (Pearson 𝑟 ) on the common 0.1◦ grid across valid radar pixels at lags up
to 4 hours for PARDIG-NRT, 10 × 10 block-averaged MRMS Instantaneous Precipitation Rate, and
IMERG Final.

    The autocorrelation decay reveals two key characteristics. First, PARDIG-NRT decorrelates rapidly
from step to step (dropping from 𝑟 = 0.79 at 15 min to 0.38 at 60 min) and closely tracks the decay
curve of ground radar (MRMS Rate: 0.67 at 15 min and 0.33 at 60 min, converging after ∼2 hours),
indicating genuine sub-hourly pattern evolution rather than near-duplicate frames. Second, IMERG
Final exhibits substantially stronger temporal persistence across all lags (𝑟 = 0.68 at 30 min and 0.51
at 60 min, vs. 0.57 and 0.38 for PARDIG-NRT). While part of this difference reflects IMERG reporting
30-minute window averages rather than instantaneous snapshots, the slower decay even at 1–2 hour
lags likely also reflects temporal smoothing from Lagrangian morphing between passive microwave
overpasses.


                                                                                                       49

## Page 50

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



A.12.2. Consistency Across Sub-Hourly Window Offsets

As described in Section 2, PARDIG operates on hourly inference windows, producing four instantaneous
frames per window at nominal offsets of 00:45 (−15 min), 00:00 (analysis time), 00:15 (+15 min),
and 00:30 (+30 min). Because the nominal atmospheric state inputs are centered at 00:00, it is
important to verify that retrieval skill remains stable across all intra-window time steps as a sanity
check on model consistency.
   Table A.12.1 presents Critical Success Index (CSI) across six precipitation thresholds evaluated
against MRMS Instantaneous Precipitation Rate for the four intra-hour offsets over CONUS (2023).

Table A.12.1 | PARDIG-NRT CSI by sub-hourly offset across precipitation thresholds. Evaluated
against MRMS Instantaneous Precipitation Rate (CONUS, 2023) for each sub-hourly offset within the
inference window. Values are reported to three decimal places to examine intra-hour stability.

               Threshold     00:45 (−15 min)        00:00     00:15 (+15 min)        00:30 (+30 min)
               0.2 mm/h             0.484           0.487            0.486                  0.483
               1.0 mm/h             0.426           0.428            0.428                  0.424
               4.0 mm/h             0.277           0.278            0.278                  0.275
               7.0 mm/h             0.215           0.215            0.215                  0.213
               15.0 mm/h            0.194           0.194            0.192                  0.190
               25.0 mm/h            0.146           0.146            0.142                  0.140

    Across all thresholds, the maximum CSI variation between offsets is ≤ 0.006 (e.g., 0.424–0.428
at 1 mm/h). The slight dip at the 00:30 offset (furthest from the centers of the input and target
windows) is consistent with expectations but negligible in practice. This stability confirms that
PARDIG-NRT delivers reliable, consistent precipitation estimates across all sub-hourly output steps,
without phase-dependent artifacts or substantial skill degradation away from the nominal analysis
hour.


A.13. Accumulation Timescale Evaluation
While our primary evaluations focus on hourly resolution (Figure 2 and Appendix A.10), many
operational hydrology, flood prediction, and agricultural applications require sub-daily or daily
precipitation accumulations. Evaluating longer accumulation windows also tests whether temporal
integration, which smooths out short-term phase and timing errors in numerical weather prediction
and satellite products, closes the skill gap with PARDIG.
   Figure A.13.1 presents the multi-year average Critical Success Index (CSI, 2016–2023) as a
function of precipitation accumulation for 6-hour (1.2–42 mm/6h) and 24-hour (2.4–144 mm/24h)
windows across the three regional gauge-radar networks: MRMS (CONUS), EURADCLIM (Europe),
and JMA Radar-AMeDAS (Japan).
     At the 6-hour timescale, PARDIG-NRT and PARDIG-LR outperform all external baselines, including
MSWEP-GC, at every threshold across all three radar networks (Figure A.13.1a1–a3), with the two
variants achieving comparable CSI values. At 24-hour accumulations (Figure A.13.1b1–b3), PARDIG-
NRT leads every baseline across all thresholds over CONUS and Japan (with PARDIG-LR trailing
only MSWEP-GC slightly around 24–48 mm/24h over CONUS), whereas over Europe (EURADCLIM),
daily gauge-corrected MSWEP-GC matches PARDIG at 2.4 mm/24h and slightly exceeds both PARDIG
variants at moderate daily totals (12–48 mm/24h; e.g., 0.26 vs. 0.24 CSI at 24 mm/24h) before
falling below both PARDIG-NRT and PARDIG-LR at heavy daily extremes (96–144 mm/24h).


                                                                                                       50

## Page 51

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.13.1 | CSI vs precipitation accumulation threshold for 6-hour and 24-hour windows
across regional radar networks (2016–2023) for MRMS (CONUS, column 1), EURADCLIM (Eu-
rope, column 2), and JMA Radar-AMeDAS (Japan, column 3). (a1–a3) 6-hour accumulation (1.2–
42 mm/6h). (b1–b3) 24-hour accumulation (2.4–144 mm/24h).

A.14. Temporal Generalization
All PARDIG models are trained on GPM CORRA observations through December 2023. To evaluate
temporal stability and verify whether the model suffers from overfitting to training periods or specific
sensor characteristics, we analyze multi-year performance along two complementary axes:

   (i) Independent Ground Truth (Radar): Year-by-year evaluation against gauge-adjusted radar
       networks across three continents: MRMS (CONUS, 2016–2025, including the held-out 2024–
       2025 years), EURADCLIM (Europe, 2016–2023), and JMA Radar-AMeDAS (Japan, 2016–2025,
       including the held-out 2024–2025 years).
  (ii) Training Sensor Evaluation (GPM): Year-by-year evaluation against GPM CORRA satellite
       observations across 2016–2025 (with 2016–2023 representing in-training observations and
       2024–2025 as the held-out test years).

A.14.1. Multi-Year Radar Stability

Figure A.14.1 displays CSI across individual years for three precipitation thresholds: light (1 mm/h),
moderate (4 mm/h), and heavy (15 mm/h). Numerical yearly CSI values at 1 mm/h are provided in
Table A.14.1.
   Across all three radar networks and all evaluated thresholds, PARDIG performance is consistent
over time, with PARDIG-NRT and PARDIG-LR achieving the highest CSI across all evaluated years.
Over Europe (EURADCLIM), CONUS (MRMS), and Japan (JMA Radar-AMeDAS), yearly CSI curves
show little interannual variation across the multi-year period. In the held-out 2024–2025 years,

                                                                                                        51

## Page 52

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



PARDIG-NRT performance remains in line with in-training years across both CONUS (CSI = 0.49
and 0.48 at 1 mm/h in 2024 and 2025, compared to 0.48 in 2023; and ∼0.24–0.25 across 2023–
2025 at 15 mm/h) and Japan (CSI = 0.51 and 0.49 at 1 mm/h in 2024 and 2025, compared to
0.49–0.52 during 2016–2023). Notably, at 15 mm/h over CONUS (Figure A.14.1(c1)), PARDIG-NRT
CSI rises steadily from ∼0.16 in 2016 to ∼0.24–0.25 in the held-out 2024–2025 years (whereas
PARDIG-LR remains flat), a trend we hypothesize may be linked to progressive improvements in
GOES geostationary observations over the Americas.
     While categorical verification at high hourly thresholds (≥ 10–15 mm/h) is often viewed as
challenging due to event sparsity and spatial displacement penalties, Figure A.14.1 indicates that
annual radar-based evaluations can remain relatively stable even at 15 mm/h. Across the evaluated
networks, interannual variations are modest, and the relative performance ordering among products
is largely preserved from year to year. When aggregated over a full annual cycle of radar observations,
the sample size of heavy precipitation pixels appears sufficient to support informative comparisons
between products.

Table A.14.1 | Yearly CSI at 1 mm/h across radar networks. Years 2024–2025 are held-out test years
for PARDIG-NRT on MRMS (CONUS) and JMA Radar-AMeDAS (Japan); dashes indicate unavailable
full-year records (PARDIG-LR and EURADCLIM end in 2023, and IMERG Final and MSWEP-GC were
not available for all of 2025). Values are reported to three decimal places to examine interannual
stability. Best product per year in bold.

Product       2016 2017 2018 2019 2020 2021 2022 2023 2024 (Held-out) 2025 (Held-out)
(a) MRMS (CONUS)
PARDIG-NRT 0.455 0.465 0.506 0.504 0.506 0.478 0.478 0.475                              0.489          0.480
PARDIG-LR 0.479 0.480 0.497 0.499 0.491 0.458 0.452 0.447                                 —              —
IMERG Final 0.384 0.378 0.389 0.388 0.378 0.361 0.364 0.366                             0.371            —
IMERG Early 0.350 0.344 0.355 0.350 0.339 0.323 0.330 0.330                             0.324          0.300
MSWEP-GC 0.419 0.420 0.436 0.434 0.431 0.428 0.431 0.422                                0.426            —
ERA5        0.258 0.266 0.275 0.282 0.283 0.279 0.289 0.283                             0.300          0.271
HRES        0.274 0.286 0.299 0.318 0.320 0.310 0.302 0.301                             0.321          0.288
(b) EURADCLIM (Europe)
PARDIG-NRT 0.347 0.339 0.337 0.344 0.348 0.349 0.313 0.328                                —             —
PARDIG-LR 0.351 0.342 0.333 0.341 0.347 0.341 0.301 0.313                                 —             —
IMERG Final 0.281 0.270 0.257 0.264 0.269 0.268 0.245 0.256                               —             —
IMERG Early 0.255 0.245 0.234 0.241 0.244 0.240 0.221 0.235                               —             —
MSWEP-GC 0.288 0.286 0.278 0.284 0.285 0.282 0.252 0.271                                  —             —
ERA5        0.202 0.204 0.189 0.199 0.205 0.198 0.178 0.195                               —             —
HRES        0.213 0.219 0.205 0.221 0.229 0.224 0.194 0.208                               —             —
(c) JMA Radar-AMeDAS (Japan)
PARDIG-NRT 0.510 0.495 0.512 0.512 0.519 0.518 0.494 0.514                              0.513          0.489
PARDIG-LR 0.494 0.476 0.498 0.502 0.501 0.494 0.481 0.478                                 —              —
IMERG Final 0.374 0.347 0.365 0.372 0.371 0.374 0.363 0.369                             0.371            —
IMERG Early 0.343 0.318 0.337 0.343 0.346 0.343 0.336 0.342                             0.332          0.287
MSWEP-GC 0.382 0.361 0.384 0.382 0.386 0.394 0.380 0.391                                0.377            —
ERA5        0.305 0.296 0.311 0.305 0.309 0.311 0.297 0.309                             0.302          0.282
HRES        0.319 0.318 0.338 0.337 0.343 0.344 0.315 0.326                             0.320          0.303




                                                                                                               52

## Page 53

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.14.1 | Yearly CSI stability across radar networks for MRMS (CONUS, 2016–2025),
EURADCLIM (Europe, 2016–2023), and JMA Radar-AMeDAS (Japan, 2016–2025) at 1 mm/h (top
row), 4 mm/h (middle row), and 15 mm/h (bottom row). The PARDIG-NRT held-out years 2024–2025
are shaded on the MRMS and JMA Radar-AMeDAS panels (PARDIG-LR and EURADCLIM end in 2023,
and IMERG Final and MSWEP-GC end in 2024 as full-year 2025 records were not available). Numerical
values at 1 mm/h are provided in Table A.14.1 (with paired significance tests in Table A.14.2).




                                                                                                      53

## Page 54

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



A.14.2. Statistical Significance of Inter-Product Differences

The year-by-year CSI results in Table A.14.1 enable formal testing of whether PARDIG’s improvement
over baseline products is statistically significant across evaluation years. We apply paired 𝑡 -tests,
treating each year’s CSI as a paired observation, across all shared evaluation years per radar network.
   Table A.14.2 reports, for each PARDIG–baseline pair and radar network, the mean CSI difference
(ΔCSI), its interannual standard deviation (𝜎), the paired 𝑡 -statistic, and the 𝑝-value. All comparisons
reach 𝑝 < 0.001 over CONUS (9–10 shared years), Europe (8 years), and Japan (9–10 shared years),
confirming statistically significant improvements over every external baseline.

Table A.14.2 | Statistical significance of CSI differences at 1 mm/h (paired 𝑡 -tests across evaluation
years). 𝑛: number of years; Δ: mean CSI difference (PARDIG-NRT minus baseline); 𝜎: interannual
standard deviation of the difference.

                      Region      vs Baseline        𝑛        Δ          𝜎         𝑡          𝑝
                                  IMERG Final       9 +0.109 0.018               18.2     <0.001
                                  IMERG Early       10 +0.149 0.022              21.5     <0.001
                      CONUS       MSWEP-GC           9 +0.056 0.013              12.6     <0.001
                                  ERA5              10 +0.205 0.015              42.2     <0.001
                                  HRES              10 +0.182 0.012              48.5     <0.001
                                  IMERG Final        8    +0.074 0.006           33.5     <0.001
                                  IMERG Early        8    +0.099 0.007           42.3     <0.001
                      Europe      MSWEP-GC           8    +0.060 0.004           41.1     <0.001
                                  ERA5               8    +0.142 0.007           60.3     <0.001
                                  HRES               8    +0.124 0.006           59.5     <0.001
                                  IMERG Final       9 +0.142 0.006              72.0      <0.001
                                  IMERG Early       10 +0.175 0.011              48.1     <0.001
                      Japan       MSWEP-GC           9 +0.128 0.007              55.4     <0.001
                                  ERA5              10 +0.205 0.005             137.5     <0.001
                                  HRES              10 +0.181 0.007              79.1     <0.001



A.14.3. Training Set Memorization vs Out-of-Sample Generalization

To evaluate whether the model exhibits memorization of the training set, Figure A.14.2 examines
PARDIG instantaneous precipitation rate against GPM CORRA observations across individual years
(2016–2025), and Table A.14.3 details numerical values across thresholds.
    When evaluated against GPM directly (Figure A.14.2), PARDIG shows slightly higher performance
on in-training years (2016–2023, where CSI averages ∼0.51 at 1 mm/h), followed by a modest
decrease in the held-out 2024–2025 years (CSI = 0.47 in both 2024 and 2025). This occurs because
the 2016–2023 GPM evaluation is performed directly on the training swaths (the exact training
examples), whereas 2024–2025 represent unseen satellite orbits. Notably, performance across the
two held-out years is virtually identical across all thresholds, indicating no temporal drift beyond the
training horizon.
    In contrast, independent ground truth networks such as MRMS and JMA Radar-AMeDAS are
evaluated over continuous geographic domains where GPM orbital swaths have negligible spatial-
temporal overlap (∼245 km swath width with revisit times of several days, intersecting only a few
percent of the continuous domain). Consequently, radar evaluations even during 2016–2023 are
essentially out-of-sample with respect to the training set.


                                                                                                        54

## Page 55

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



    Comparing Figure A.14.1 (independent ground radar) and Figure A.14.2 (training target) demon-
strates that while in-sample GPM scores reflect a degree of training example memorization, out-of-
sample ground-radar performance remains steady in 2024–2025 relative to prior years. This strongly
suggests that PARDIG learns generalizable meteorological relationships rather than memorized sen-
sor or time-period features, and that its operational skill does not meaningfully degrade between
in-training years and held-out future periods.




Figure A.14.2 | GPM instantaneous rate yearly evaluation across thresholds (0.2, 1, 4, 7, 15,
25 mm/h) for PARDIG-NRT spanning 2016–2025. The held-out test years (2024–2025) are highlighted
with orange shading, illustrating the expected difference between in-sample evaluation on training
swaths (2016–2023) and out-of-sample evaluation (2024–2025), which contrasts with the steady year-
over-year performance observed on spatially independent radar networks (Figure A.14.1). Numerical
values are provided in Table A.14.3.

Table A.14.3 | Yearly CSI across precipitation thresholds against GPM instant rate (PARDIG-NRT).
Years 2016–2023 represent in-training observations; 2024–2025 are held-out test years. Values are
reported to three decimal places to demonstrate interannual stability.

   Threshold 2016 2017 2018 2019 2020 2021 2022 2023 2024 (Held-out) 2025 (Held-out)
   0.2 mm/h 0.555 0.560 0.560 0.566 0.565 0.563 0.562 0.564                           0.504             0.502
   1 mm/h 0.490 0.495 0.508 0.514 0.513 0.513 0.510 0.514                             0.468             0.465
   4 mm/h 0.378 0.382 0.392 0.397 0.396 0.395 0.391 0.396                             0.352             0.350
   7 mm/h 0.302 0.303 0.306 0.310 0.309 0.307 0.303 0.309                             0.272             0.269
   15 mm/h 0.217 0.218 0.214 0.215 0.218 0.213 0.212 0.219                            0.192             0.189
   25 mm/h 0.182 0.182 0.174 0.176 0.179 0.174 0.174 0.180                            0.156             0.151



A.15. GPM-Based Regional Evaluation
While the main text evaluates PARDIG against independent ground truth, these sources are geo-
graphically restricted to well-instrumented land areas. To evaluate precipitation retrieval skill across
broader portions of the globe, we evaluate PARDIG-NRT against held-out GPM CORRA instantaneous
precipitation rate observations (2024–2025). Because GPM CORRA observations provide quasi-global
coverage between 67◦ S and 67◦ N, they enable a systematic assessment of performance across distinct

                                                                                                                55

## Page 56

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations



geographic and climatic regimes. At the same time, two caveats apply to this analysis: first, although
evaluating on held-out years avoids direct training-set memorization and yields stable interannual
scores (as shown in the preceding section when comparing 2024 and 2025), GPM CORRA remains
the training target, so any systematic observational biases shared by GPM and PARDIG (such as
underestimating light drizzle or snowfall) will not be captured here; second, because CSI is sensitive
to the underlying climatology, absolute scores across disparate regimes (e.g., tropics, arid regions, and
oceans) should be compared with caution. Even so, this evaluation provides a valuable estimate of
PARDIG’s relative performance across regions where independent ground-based networks are sparse
or absent.
    Figure A.15.1 and Table A.15.1 report Critical Success Index (CSI) across six precipitation thresh-
olds (0.2 to 25 mm/h) for the global domain (±67◦ ) and sixteen regional domains organized into
three groups: latitudinal bands, continental regions, and major ocean basins:

1. Latitudinal stratification: Partitioning the globe into the Northern Extratropics, Tropics, and
   Southern Extratropics reveals a clear tropical-to-extratropical gradient around the global baseline:
   retrieval skill peaks in the Tropics and steps down into both extratropical bands. Within the
   extratropics, the Northern Hemisphere scores slightly higher than the Southern Hemisphere at
   most thresholds, consistent with its larger landmass fraction and the higher skill observed over
   continents than over oceans.
2. Continental regions: Seven of the eight continental domains generally exceed the global bench-
   mark and exhibit remarkably consistent skill across diverse climate zones: all seven fall within
   a narrow range of CSI = 0.50–0.54 at 1 mm/h and 0.18–0.21 at 15 mm/h, spanning both
   well-instrumented mid-latitude landmasses (North America, East Asia, Australia) and tropi-
   cal/subtropical continents (South America, Northern and Southern Africa, Southeast Asia). Strong
   and uniform performance across the latter is of particular practical importance, since applications
   in these regions rely most heavily on global products for lack of local observational alternatives.
   The sole exception is Europe, which scores below the global average (CSI = 0.42 at 1 mm/h) and
   substantially lower than North America and East Asia despite comparable mid-latitude coverage.
   Crucially, this pattern is not unique to GPM: in the independent ground-radar evaluations (Ta-
   ble A.10.1), all evaluated products exhibit a comparable drop over Europe against EURADCLIM
   relative to MRMS over CONUS and JMA over Japan. While reduced GPM DPR sensitivity to high-
   latitude light rain and snow, or geostationary sensor differences may contribute, the parallel drop
   across operational baselines might suggest that European precipitation regimes are intrinsically
   more challenging across both satellite and NWP systems.
3. Major ocean basins and land–ocean contrast: Because oceans cover roughly 70% of the ±67◦
   domain, the global aggregate is primarily governed by marine precipitation. Across all five major
   ocean basins, detection skill at light-to-moderate thresholds clusters tightly near the global mean
   and sits systematically below the non-European continents. At moderate-to-heavy thresholds
   (≥ 4 mm/h), the four subtropical-to-extratropical Pacific and Atlantic basins track one another
   closely, whereas the Indian Ocean, which extends into the deep tropics, retains substantially higher
   heavy-rain skill, mirroring the tropical-to-extratropical gradient seen in the latitudinal bands.




                                                                                                        56

## Page 57

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Figure A.15.1 | PARDIG-NRT regional CSI across precipitation thresholds against held-out GPM
CORRA (2024–2025). Critical Success Index is evaluated across six precipitation thresholds (0.2, 1,
4, 7, 15, and 25 mm/h) for the global domain and sixteen regional domains organized into three
groups (Latitudinal Bands, Continental Regions, and Major Ocean Basins). Numerical values are
provided in Table A.15.1.




                                                                                                       57

## Page 58

PARDIG: Global Precipitation Estimates Learned from Sparse Satellite Observations




Table A.15.1 | PARDIG-NRT regional CSI across precipitation thresholds. Evaluated against held-
out GPM CORRA instantaneous precipitation rate observations (2024–2025), stratified by geographic
domain.

  Region         Latitude         Longitude       0.2 mm/h 1 mm/h 4 mm/h 7 mm/h 15 mm/h 25 mm/h
  Global (±67◦ ) 67◦ S–67◦ N 180◦ W–180◦ E           0.50         0.47       0.35        0.27          0.19   0.15
  (a) Latitudinal Bands
  N. Extratropics 20◦ N–65◦ N 180◦ W–180◦ E          0.52         0.46       0.32        0.24          0.16   0.14
  Tropics         20◦ S–20◦ N 180◦ W–180◦ E          0.52         0.51       0.39        0.30          0.21   0.17
  S. Extratropics 65◦ S–20◦ S 180◦ W–180◦ E          0.49         0.44       0.32        0.24          0.15   0.12
  (b) Continental Regions
  N. America     25◦ N–60◦ N 125◦ W–75◦ W            0.54         0.50       0.37        0.28          0.21   0.17
  S. America     40◦ S–5◦ N  75◦ W–40◦ W             0.57         0.54       0.38        0.28          0.19   0.12
  Europe         36 N–65 N 10◦ W–40◦ E
                    ◦     ◦                          0.51         0.42       0.26        0.18          0.12   0.09
  N. Africa      5◦ N–35◦ N   15◦ W–40◦ E            0.55         0.52       0.37        0.30          0.20   0.12
  S. Africa      35 S–5 N
                    ◦   ◦     12◦ E–40◦ E            0.55         0.52       0.37        0.29          0.20   0.13
  SE Asia        10 S–22 N 95◦ E–130◦ E
                    ◦     ◦                          0.56         0.54       0.39        0.30          0.21   0.17
  E. Asia        22◦ N–55◦ N 100◦ E–142◦ E           0.56         0.51       0.36        0.28          0.20   0.17
  Australia      39◦ S–12◦ S 114◦ E–154◦ E           0.56         0.51       0.35        0.26          0.18   0.15
  (c) Major Ocean Basins
  N. Pacific     20◦ N–55◦ N 145◦ E–130◦ W           0.54         0.49       0.33        0.24          0.15   0.12
  S. Pacific     55◦ S–20◦ S 180◦ E–75◦ W            0.54         0.48       0.34        0.25          0.14   0.12
  N. Atlantic    20◦ N–58◦ N 55◦ W–15◦ W             0.52         0.46       0.32        0.23          0.14   0.12
  S. Atlantic    50◦ S–10◦ S  35◦ W–10◦ E            0.52         0.47       0.32        0.23          0.12   0.10
  Indian Ocean   45◦ S–5◦ N   50◦ E–95◦ E            0.50         0.48       0.37        0.28          0.20   0.16




                                                                                                                     58
