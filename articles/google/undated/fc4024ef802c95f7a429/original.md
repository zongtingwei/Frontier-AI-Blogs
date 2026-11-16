# Flood forecasting with machine learning models in an operational framework

Source: https://arxiv.org/pdf/2111.02780

## Page 1

Flood forecasting with machine learning models in an
operational framework
Sella Nevo1, Efrat Morin*2, Adi Gerzi Rosenthal1, Asher Metzger1, Chen Barshai1, Dana Weitzner1,
Dafi Voloshin1, Frederik Kratzert1, Gal Elidan1,2, Gideon Dror1, Gregory Begelman1, Grey
Nearing1, Guy Shalev1, Hila Noga1, Ira Shavitt1, Liora Yuklea1, Moriah Royz1, Niv Giladi1, Nofar
Peled Levi1, Ofir Reich1, Oren Gilon1, Ronnie Maor1, Shahar Timnat1, Tal Shechter1, Vladimir
Anisimov1, Yotam Gigi1, Yuval Levin1, Zach Moshe1, Zvika Ben-Haim1, Avinatan Hassidim1, Yossi
Matias1


1 Google Research, Tel-Aviv, Israel

2 Hebrew University of Jerusalem, Jerusalem, Israel




* Corresponding author: Efrat Morin, Institute of Earth Sciences, Hebrew University of Jerusalem,
Safra Campus, Jerusalem 91904, Israel, Email: efrat.morin@mail.huji.ac.il




                                               1

## Page 2

Abstract:
Google’s operational flood forecasting system was developed to provide accurate real-time flood
warnings to agencies and the public, with a focus on riverine floods in large, gauged rivers. It
became operational in 2018 and has since expanded geographically. This forecasting system
consists of four subsystems: data validation, stage forecasting, inundation modeling, and alert
distribution. Machine learning is used for two of the subsystems. Stage forecasting is modeled
with the Long Short-Term Memory (LSTM) networks and the Linear models. Flood inundation is
computed with the Thresholding and the Manifold models, where the former computes inundation
extent and the latter computes both inundation extent and depth. The Manifold model, presented
here for the first time, provides a machine-learning alternative to hydraulic modeling of flood
inundation. When evaluated on historical data, all models achieve sufficiently high-performance
metrics for operational use. The LSTM showed higher skills than the Linear model, while the
Thresholding and Manifold models achieved similar performance metrics for modeling inundation
extent. During the 2021 monsoon season, the flood warning system was operational in India and
Bangladesh, covering flood-prone regions around rivers with a total area of 287,000 km2, home
to more than 350M people. More than 100M flood alerts were sent to affected populations, to
relevant authorities, and to emergency organizations. Current and future work on the system
includes extending coverage to additional flood-prone locations, as well as improving modeling
capabilities and accuracy.


Key-words:
Riverine floods, operational flood warning system, machine learning, stage forecasting, flood
inundation, India, Bangladesh




                                               2

## Page 3

1. Introduction
Floods are a major natural threat to populations worldwide, causing thousands of fatalities and
resulting in large economic damages annually. Jonkman (2005) analyzed a natural disaster
database (EM-DAT, 2021) and found that over a 27 year period more than 175,000 people were
killed and close to 2.2 billion were affected by floods worldwide. These numbers are likely an
underestimation due to unreported events. Furthermore, UNISDR (2015) reported flooding to be
the most frequent weather-related natural disaster, affecting the largest number of people
globally, and with annual economic damage of more than $30 billion. Population growth,
urbanization, and the changing climate have led to an increase in these numbers in recent
decades - a trend that is likely to continue (Blöschl et al., 2019). Flooding vulnerability is especially
significant in low-income and middle-income countries where adequate flood mitigation measures
are often lacking or of limited quality and floodplains are often heavily populated (Alfieri et al.,
2018). In such regions, operational flood warning systems are key to saving lives and reducing
risks and damages (Hallegatte, 2012; World Meteorological Association, 2013).


Operational flood warning systems vary in their structure, data sources, and model types,
depending on their specific target region, size of basins, available data and resources, and the
system development approach (e.g, Emerton et al., 2016; Georgakakos, 2017; Krajewski et al.,
2017; Shrestha et al., 2015; Werner et al., 2009; among many others). Many of the systems
include real-time or forecast weather forcing data as an input into hydrological models, which in
turn compute runoff and route flow through the river network, outputting streamflow at locations
of interest. Flood warning systems often include an inundation modeling component (Teng et al.,
2017) that translates the forecasted streamflow into a mapping of flood extent and depth (e.g.,
Bhatt et al., 2017; de Almeida et al., 2012). Inundation patterns in large rivers are often complex
and depend on the river’s morphology (e.g., meandering or braided rivers) and floodplain
properties, such as the topography and land cover. They are also influenced by human actions,
for example, structures that alter the natural flow of the water over the floodplain.
While flood warning systems are deployed in operational frameworks in different regions across
the world, there is a lack of evaluation studies of such systems, presumably resulting from the
difficulty in accessing ground truth data and the lower priority of the evaluation task in an
operational environment (exceptions can be found in Welles and Sorooshian, 2009; Zalenski et
al., 2017). It is important, however, to encourage agencies and companies responsible for flood
warning operations to invest effort in evaluating and reporting performances, not only for


                                                   3

## Page 4

assessing the forecast and warning reliability but also for benchmarking and developing the
common scientific knowledge that can lead to further improvement and innovation. In the current
study, we hope to contribute to this scientific effort.


Two main modeling components are important for flood warning systems, these are (i) a
streamflow forecast model and (ii) an inundation model. Recent advances in the accuracy of data-
driven and machine learning (ML) methods have affected a large variety of real-life applications
(e.g., He et al., 2016; Devlin et al., 2019), and encourage the use of such methodologies as core
drivers for those two modeling components. Earlier studies showed the potential of such models
(e.g., Hsu et al., 1995; Tiwari and Chatterjee, 2010). More recent studies have found ML, and
especially deep learning methods, to be a promising approach for streamflow modeling, providing
improvements over prominent conceptual models in prediction accuracy, scalability, and regional
generalization (e.g., Mosavi et al., 2018). Kratzert et al. (2019b) showed improved predictions
relative to conceptual models by using Long Short-Term Memory (LSTM) deep neural networks
in more than 500 basins in the US. In this case, regionally calibrated ML models outperformed
not only regionally calibrated conceptual models but also conceptual models that were calibrated
for each basin separately. Kratzert et al., (2019a) found that even in basins that contributed no
training data (i.e., effectively ungauged basins), the LSTM models performed better than
conceptual models that were calibrated to long data records in every basin (i.e., in gauged basins).
Xiang and Demir (2020) demonstrated high skill in streamflow forecasting using a deep recurrent
neural network for 125 stream gauges in Iowa, US.
ML methods have been shown to be promising for flood inundation modeling as well, providing a
plausible alternative to physically-based hydraulic models, that are both highly computationally
demanding and challenging to use in operational flood forecasting systems (Kabir et al., 2020).
For example, artificial neural networks were utilized by Chang et al. (2018) and Chu et al. (2020)
to provide forecasts of flood inundation maps for rivers in Malaysia and Australia, respectively;
and, Kabir et al. (2020) utilized convolutional neural networks to predict with high accuracy
spatially distributed water depths for large flood events in an urban area in the UK.
While previous studies provided encouraging results, it is rare to find actual operational systems
with ML models as their core components that are capable of computing timely and accurate flood
warnings. In 2017, Google launched the Flood Forecasting Initiative, which aims to utilize
Google’s data, computational resources, and ML expertise to reduce flood-related fatalities and
harms. Since then, these efforts have been progressing in scale and in accuracy, with the aim of
eventually providing highly accurate flood forecasts globally. The first version of Google’s flood

                                                   4

## Page 5

warning system was operational from 2018, initially at a limited scale in India. Following further
development of ML modeling components and a substantial improvement in coverage and
performance, the system provided forecasts for the majority of India and Bangladesh in the
monsoon seasons of 2021.
This paper is aimed at two goals: (i) to present Google’s end-to-end operational flood warning
system and its current deployment in India and Bangladesh for the monsoon season 2021
(Section 2); (ii) to evaluate ML models for river stage forecasting and for inundation used in this
system (Section 3); and, (iii) to present a new ML methodology for modeling flood inundation
extent and depth (the Manifold model, Section 2.3b). Since the results describe an operational
deployment, we hope to contribute to reducing the aforementioned scarcity of information on
operational performance by assessing the utility of the different ML models presented here in an
operational framework.




   2. End-to-end real-time operational flood warning system
Google’s end-to-end flood warning system is designed to obtain real-time data from different
sources and to forecast future river stages and high-resolution flood inundation at locations along
the river network. These forecasts are disseminated in the form of flood alerts to relevant
agencies, as well as being sent out directly to the public. In its present form, the system is
designed for deployment in large gauged rivers, implying stream gauge data availability, relatively
slow response, and potentially complex inundation areas during floods.
Stream gauges in locations of interest are defined as target gauges. Each target gauge has a pre-
defined warning stage threshold, above which an alert should be issued, and a pre-defined
maximal lead time, which is the maximal time in the future the forecast can be given for. In
addition, an area of interest (AOI) is defined for each target gauge, representing the surrounding
region around the river and the gauge where the inundation model is applied.


This system is currently based on river stage data rather than discharge, which is more commonly
used in physics-based and conceptual hydrological models. This is due to the wide abundance of
stage data (historical and real time), while discharge data are more scarcely available and suffer
from inaccuracies related to uncertainties in stage-discharge relationships (Ocio et al., 2017;
McMillan & Westerberg, 2015). Whereas it is difficult to use stage data to calibrate conceptual




                                                5

## Page 6

hydrology models (Jian et al., 2017), deep learning models do not have this problem and can be
trained directly on stage data.


The general structure of the real-time flood warning system is outlined in Figure 1. Since Google's
system is designed to be implemented in many countries and eventually globally, it is described
first in general terms in Sections 2.1-2.4, followed by Section 2.5 that describes the details of the
deployment in the 2021 monsoon season.




Figure 1. The operational flood warning system scheme. The first step is the ingestion, quality control and
correction of stream stage measurements, precipitation measurements and precipitation forecast data. The
validated data serve as an input to the stage forecast models (Linear and LSTM models) in the second
step. An inundation model (Thresholding or Manifold) is applied in the third step for forecasted stages that
pass the warning threshold. The final step is the dissemination of alerts to relevant agencies, including
emergency forces, and to the public.




2.1. Data management
In the first step, the following real-time data are ingested, quality controlled, corrected, and pre-
processed:
Stream gauge measurements of water stage (obtained from the data provider, e.g., national water
authorities): Stage data are acquired in near-real-time for the target gauges and their upstream
gauges, if available. In some countries, the stage is measured manually and prone to many kinds
of human mistakes; even automated telemetry gauges frequently produce erroneous data.

                                                     6

## Page 7

Therefore, all near-real-time stage data go through a series of validation and correction
procedures as follows: (i) typical manual errors are identified (e.g., a decimal point in the wrong
place) and corrected; (ii) stage record statistics are used to identify unreasonable stage data or
stage differences from the previous readings (the suspicious data are either removed or retained,
based on a set of ad-hoc criteria); and, (iii) short periods of missing data are filled by linear
interpolation. The temporal resolution of near-real-time stage data may vary among providers.
The currently deployed systems in India and Bangladesh both use hourly stage data.
Satellite-derived precipitation data from the Integrated Multi-satellitE Retrievals for GPM (IMERG,
Early Run) (Huffman et al., 2014): IMERG Early Run data is available with a latency of 12 hours,
quasi-global coverage and a resolution of 0.1o in space and 30-min in time. Data are quality
controlled and corrected by removing negative and missing data values and by applying an upper
rain intensity threshold (set as 200 mm/h for the current deployment). The data are spatially
averaged over the drainage area of each target gauge, and integrated in time to match the
temporal resolution of near-real-time stage data (hourly in the current deployment).




2.2. Stage forecast modeling
The stage forecast models are responsible for computing forecasted river stage data at target
gauges. The system includes two types of models: 1) A model based on multiple linear regression,
and, 2) a model based on a Long Short-Term Memory (LSTM) network, a type of recurrent neural
network which is structured to learn long-term input-output dependencies. Linear models have
been used in operational systems to simulate relationships between upstream and downstream
river stages (In India for example, World Bank, 2015), whereas the LSTM has been shown in
recent years to improve hydrological simulations relative to conceptual models (e.g., Kratzert et
al., 2018; Hu et al., 2019; Feng et al., 2020; Xiang et al., 2020).
(a) Linear model (Figure 2a): The model input includes past river stages from the target gauge
and its upstream gauges (typically 2-5 gauges) for each time step. The output is a future river
stage at the target gauge for a given lead time. A multiple linear regression model is trained with
historical records of the above inputs and outputs. The model is optimized using the mean square
error (MSE) loss function with L2 regularization (i.e., a squared sum of coefficients is added as a
penalty term). Linear models are trained separately for each target gauge, with a separate linear
model trained for all lead times up to the gauge’s maximal lead time (for example, a target gauge
with a selected maximal lead time of 24 hours and hourly resolution implies 24 trained Linear
models).

                                                  7

## Page 8

(b) Long Short-Term Memory network (LSTM) (Figure 2b): The LSTM model consists of two
LSTMs: a sequence-to-one hindcast model and a sequence-to-sequence forecast model, where
the output of the hindcast model is used as the initial state of the forecast model. The hindcast
model processes data from past days sequentially, taking the following variables as inputs at each
timestep: (i) IMERG precipitation, (ii) near-real-time stage, and (iii) a linear combination of stage
measurements from upstream gauges over some upstream “lookback” period (typically a few
days). The linear combination of stage measurements is produced by a separate linear layer with
gauge-specific weights that combines a (variable) number of upstream inputs per gauge into five
features that are fed as inputs into the hindcast LSTM. The hindcast LSTM runs until the current
time (defined to be the time of the last available measurement). The final cell state and hidden
state (c(t) and h(t) in Figure 2b) of the hindcast LSTM are passed through a fully connected layer
and the output of this “state handoff” layer is used as the initial cell state and hidden state (c0(t)
and h0(t) in Figure 2b) of the forecast LSTM. The forecast LSTM advances one step for every
lead time, producing the relevant forecasts for all lead times up to the maximal one. The basic
principle of using a state handoff between two LSTMs was adopted from Gauch et al. (2021). In
the original use, the state handoff allowed modeling at multiple timescales, while here we use this
structure to differentiate between the different inputs that are available in real-time during hindcast
and forecast (specifically, the availability of precipitation measurements).
All weights of the LSTMs (hindcast and forecast) are shared between all target gauges (i.e., they
are regionally calibrated). The only gauge-specific weights are those of the linear upstream
combiner layer which allows the architecture to accommodate varying numbers of upstream
gauges, travel times, sizes of tributaries, etc.
The system estimates the uncertainty of the water stage following the approach detailed in Klotz
et al. (2021). The time-dependent distribution over the predicted stage is modeled using a
(countable) mixture of asymmetric Laplacians (CMAL). The parameters of this distribution are
generated by feeding the hidden state of the forecast LSTM into a dedicated head layer for each
forecasted time step. At each time step, the loss is calculated as the negative log-likelihood of the
observed stages given the LSTM forecasts using the next maximal lead time values. It is
important to note that the likelihood-based loss function is calculated only over the outputs of the
forecast LSTM, and the hindcast LSTM is used only to initialize the forecast state. Since training
is shared for all target gauges, the maximal lead time in the training phase is taken as the
maximum of the gauge-specific values.




                                                   8

## Page 9

Figure 2. Schemes of the Linear (a) and LSTM (b) stage forecast models.


Training and validation: The stage forecast models are trained and validated with historical data
using a cross-validation scheme, in which each fold uses one year's worth of data for validation
and the rest for training (i.e., 1-year leave-out). For operational use, the models were retrained on
the full data set to produce the best real-time forecasts possible.


                                                  9

## Page 10

Exceedance of warning threshold and output to the inundation model: For each target gauge, if
the maximal forecasted river stage between the forecast’s “current time” and the gauge’s maximal
lead time is above the predefined gauge-specific warning threshold, an alert is issued, and this
maximal stage is used for inundation mapping (Section 2.3).


External forecasts: In addition to stage forecasts derived by the models described above, the
flood warning system allows for using forecasts from external sources, such as models operated
by the relevant national hydrology or hydrometeorology authorities. External forecasts are also
compared with gauge-specific warning thresholds and, if exceeded, are used for inundation
mapping (Figure 1).




2.3. Inundation modeling
The inundation models are responsible for translating forecasted river stages into flood extent
maps that delineate the projected flooded regions in areas of interest around gauges (i.e., AOIs).
An additional potential output is the inundation depth at each flooded pixel in the AOI. In large
rivers, the water stage varies relatively slowly with time due to the large volumes involved;
therefore, the flood extent is computed based on the forecasted stage for a given time, ignoring
the river stages at previous time points (i.e., assuming the river flow is in a steady state).
Two ML models are currently utilized: 1) the Thresholding model, and, 2) the Manifold model. The
Thresholding model computes a flood inundation map; it does not require a digital elevation model
(DEM) and is easier to implement and deploy at scale, but it forecasts only flood extent (and not
depth). The Manifold model can be implemented where a DEM is available and it computes both
a flood inundation map and an inundation depth map. A third, physically-based Hydraulic model,
which also requires a DEM, is presented here for reference; it was used in the operational
framework in previous seasons, but ultimately this model was discarded because it was found to
be both less accurate and less scalable than the ML models (see Section 3.2), while its
computational cost was considerably higher (Ben-Haim et al., 2019).
(a) Thresholding model (Figure 3a): The model assumes that each pixel in the AOI becomes
inundated when the target gauge exceeds a (pixel-specific) threshold water stage. These
thresholds are learned from the series of historic stage data at the target gauge and the
corresponding state of the pixel (dry/wet) during these events (Figure 3a). Each pixel in the



                                                 10

## Page 11

inundation map is treated as a separate classification task, predicting whether the pixel will be
inundated or not. We refer to the “wet” class as the positive class.
The algorithm described below identifies pixel-specific thresholds and is aimed at maximizing
some F-score using an optimized global parameter called minimal ratio. An iterative process is
applied to each pixel. In each iteration, we find the threshold that maximizes the ratio of true wet
events (where the water stage at the gauge is above the threshold and the pixel was wet) to false
wet events (where the water stage at the gauge is above the threshold and the pixel is dry). The
threshold that maximizes this ratio is the most cost-effective threshold in the sense that it provides
the most true wets per false wet instance. At the first iteration all training events are considered;
then, after each selection of a threshold and its respective true-false ratio, events with stage
measurements above the threshold are discarded and a new iteration starts with the remaining
events. If the new true-false ratio calculated is lower than the minimal ratio parameter value, the
process stops and the final threshold for the pixel is the one found in the previous iteration. It can
be shown that for every minimal ratio parameter value, no other set of pixel-specific thresholds
achieves simultaneously better precision (i.e., fraction of all flooded pixels that are predicted as
being flooded) and recall (i.e., fraction of all pixels that are predicted to be flooded and are really
flooded); implying it is Pareto optimal. Therefore, for any F-score there exists some value of the
minimal threshold parameter which finds the thresholds that optimize this F-score.
In cases where the river stage input is higher than all past stage data, the Thresholding model’s
output inundation map is initialized from the most severe inundation extent seen in the historical
events and expanded in all directions. The expansion distance is a linear function of the difference
between the forecasted stage and the stage of the highest historical event. This Thresholding
model requires almost no site-specific data like DEMs, and no manual work, making it appealing
for large scale deployment across many AOIs in a short amount of time.
(b) Manifold model (Figure 3b): The Manifold inundation model, presented here for the first time,
provides a machine-learning alternative to hydraulic models, by computing physically reasonable
flood inundation. Its inputs are a DEM for the AOI and a target water stage. It outputs both the
flood inundation extent and the inundation depth at each AOI pixel. The model is divided into two
major parts, as can be seen below.
(b.1) Flood extent to water height algorithm
The flood extent to water height algorithm converts a DEM and an inundation extent map (i.e.,
wet/dry state for each pixel) into a water height map, which is a per-pixel water height in meters
above sea level. The algorithm tries to find a physically reasonable water height map that best
matches the input inundation map, where the physically reasonable requirement is defined as:

                                                  11

## Page 12

(1) the water height surface must be smooth, i.e. we aim to find a water height map that does not
change significantly between neighboring pixels; and, (2) the water height surface should not
have a minimum or a maximum at the interior of flooded regions. This optimization problem is not
differentiable, and thus cannot be easily solved directly. Instead, the following heuristic can be
shown to produce an optimal solution to the above optimization problem. The algorithm identifies
the boundaries of the inundated areas of the input inundation map (OpenCV findContours, 2021).
The water height at these boundaries is extracted from the corresponding DEM. In between these
boundaries, the algorithm uses the Laplace differential equation to interpolate the water heights.
The water height map is defined as a low-resolution image, where every pixel is set to be of 32x32
DEM pixels. This assures that the output map is smooth and does not contain high frequency
changes, while also reducing the computational complexity of the process. In addition, outlier
DEM pixels, which are pixels that cause high Laplace tension, are removed to assure that the
overall function is smooth.
(b.2) Gauge stage to flood depth algorithm
When inferring inundation depth for a real-time gauge water stage forecast, we do not have
access to the full current flood extent (as the extent-to-height algorithm above assumes). To be
able to provide depth in this more challenging setting, we first perform some precomputation. We
first apply the Thresholding model described above to all past events in our training data,
producing an inundation extent map for each gauge stage measurement. We then apply the flood
extent to water height algorithm described above to produce a water height map for each past
event. In real-time, when we receive an input water stage at the target gauge, the model simply
performs per-pixel piecewise-linear interpolation between the water height maps of the training
dataset to generate a new water height map corresponding to this input stage. The resulting water
height map and the DEM are then used to generate: (1) an updated inundation extent map, by
assigning a dry state to a pixel if its water height is lower than the DEM and a wet state otherwise;
and, (2) an inundation depth map, as the difference between the water height and the DEM height
for wet pixels. The use of the Thresholding model ensures that the input inundation maps (as
opposed to directly using satellite-based imagery of actual historical flood extent described below)
ensure that higher gauge stages always yield larger inundation extents, and thus removes
unnecessary noise. When the model infers an inundation depth map for a gauge’s water stage
higher than all the events in the training set, it extrapolates the water height map by adding the
gauge level difference to every pixel in the highest water height map computed from observed
gauge stages, and uses the extrapolated water height and DEM to compute the water depth map.



                                                 12

## Page 13

(c) Hydraulic model (Ben-Haim et al., 2019) (Figure 3c): The hydraulic model is a physics-based
model based on numerical solutions of the St. Venant equations (de Almeida et al., 2012). In this
implementation we assume that the river stage changes slowly, so that the flood extent at any
given moment is approximated by a steady-state simulation. This is a good approximation for
large rivers, which are the current focus of the flood warning system, where water stage changes
relatively slowly due to the large amounts of water involved.
Such physics-based models are commonly used with incoming discharge data as one of the
boundary conditions. However, in our systems the data available in real-time is the water stage.
To support this the model is simulated off-line with numerous discharge values at the upstream
boundaries. Other model parameters (e.g., roughness per AOI’s pixel) and downstream slope
boundary conditions are fixed to physical constants. Each run of the model yields a simulated
inundation map for the AOI and a water stage at the target gauge. These results are saved in a
hash table for quick retrieval. Upon receiving a real-time gauge stage forecast, the simulation with
the closest gauge water stage is found and the corresponding inundation map is used as the
model output.
The hydraulic model requires a DEM for the entire AOI, including the river bathymetry that is often
not included in DEMs based on optical imagery (as well as other sources that cannot penetrate
water). It is therefore estimated by fitting 3-equal-side trapezoids to the river cross sections with
slopes that are computed from the river banks.




                                                 13

## Page 14

Figure 3. Schemes of the Thresholding (a), Manifold (b) and Hydraulic (c) flood inundation models


Training and validation: The inundation models are trained and validated based on historical flood
events, where flood inundation extent maps from satellite data, along with the corresponding
gauge water stage measurements, are available. Similar to the stage forecast models, a 1-year
leave out cross validation scheme is used for training and validation. For operational use, the


                                                  14

## Page 15

models are retrained with all historical data. It should be noted that, contrary to flood inundation
extent, there is no ground truth data for flood inundation depth. The Manifold model is, therefore,
trained and validated only on the inundation extent. However, since the Manifold model is
constrained to only produce physically reasonable water height maps, accurate inundation extent
metrics on the test dataset imply reasonably reliable inundation depth results. More work on
validating inundation depth accuracy at scale is needed.
.
Satellite-based flood inundation maps: The synthetic aperture radar ground range detected (SAR
GRD) data from the Sentinel-1 satellite constellation are used to determine flood inundation maps
at known timepoints and locations (Schumann and Moller, 2015). At any AOI, a SAR image is
available once every several days, from which an inundation map was inferred using a binary
classifier (Torres, 2012). Every pixel within a SAR image is classified as wet/dry via a Gaussian-
mixture based classification algorithm. In order to calibrate and evaluate the classification
algorithm, we have collected a dataset of Sentinel 2 multispectral images of flood events that
coincide with the SAR image dates and locations. Reference Sentinel-2 flood maps were created
by calculating per-pixel Normalized Difference Water Index (NDWI=(B3-B8)/(B3 + B8), B3 and B8
are green and near infrared bands, respectively) and applied a threshold of 0 (McFeeters, 2013).


DEMs for target gauge AOIs: The publicly available global DEMs (e.g., NASA SRTM and MERIT)
lack the required spatial accuracy and resolution for detailed flood inundation simulation.
Furthermore, they are based on data from over a decade ago, thus failing to capture the frequent
topography changes caused by past floods. Consequently, higher-resolution, up-to-date DEMs
are constructed for each AOI from high resolution satellite optical imagery data in a process that
is based on stereographic imaging (Ben-Haim et al., 2019). To keep the DEM up to date, the
model is retrained annually based on fresh imagery in locations where flooding causes frequent
topography changes.
Model selection for target gauges: The selection of which model to use for each target gauge is
based on DEM availability for the AOI and on the performance when trained and tested with
historical data. When possible, the Manifold model is preferred as it provides forecasts of
inundated water depths in addition to the inundation map.




                                                15

## Page 16

2.4. Alerts
Alerts are distributed to government authorities, emergency response agencies, and the affected
population. The alerts include information about the forecasted water stage at the target gauge,
the inundation map, and inundation depth if available. Flood information is disseminated to the
public (affected population) over three channels (Figure 4): 1) Google Search (for example, when
searching for a flood at a specific location, or “flood near me” when located near a flood region);
2) smartphones within the forecasted flood inundated area receive a push notification on their
phone when a forecast is issued; 3) icons presented in Google maps when viewing an area with
an active flood alert. In all cases, the alert leads to a page with additional warning information,
including the forecasted stage change at the target gauge and a map view of the inundated area
and their depth, if available. In addition, relevant organizations (government agencies and NGOs)
receive flood alerts via email and specialized dashboards for their use; these likewise contain the
forecasted stage and inundation map. Special care is taken to provide the alerts in the local
language and to make it informative and actionable.




Figure 4. Examples of flood alerts sent to the public via different channels: (a) web-search; (b) smartphone
push notification (alert is shown at the local language); (c) Google Maps; (d) The Flood Hub, which is a
user interface that contains the Google flood alerts per a single village or smaller area level. It includes a
zoomed-in map of the village, water depth and the percentage of the village that is covered by water. The
river water level forecast is displayed as well.




                                                     16

## Page 17

2.5. Deployment in India and Bangladesh for the 2021 monsoon season
India and Bangladesh host the large river systems of the Indus, the Ganga, and the Brahmaputra,
that provide livelihoods for hundreds of millions of people; but at the same time, they frequently
flow over their banks, leading to loss of lives and substantial damage during the summer monsoon
season (World Bank, 2015). In fact, it was shown that Asian river floods are the most devastating
in terms of number of people killed and affected (Jonkman, 2005).
The Indian Central Water Commission (CWC), and Bangladesh Water Development Board
(BWDB) provide flood forecasts and warnings in the two countries. The CWC bases operational
forecasts primarily on a mathematical model that utilizes water stage data. Flood forecasts by
BWDB are based on predicted river discharges at upstream boundary locations and a hydraulic
model (World Bank, 2015).




Figure 5. Target gauges (circles) and AOIs (polygons) for which the system was deployed in 2021 in India
and Bangladesh.



                                                  17

## Page 18

Google's river flood warning system has been operational in India since 2018 and Bangladesh
since 2020. These systems were expanded and modified for the 2021 monsoon season. During
2021 the flood warning system handled 376 target gauges, covering watershed sizes of 350 to
1,500,000 km2 (Table S1). Of these, stage forecast models were applied to 167 target gauges,
while the others were based on external forecasts. Inundation models were applied to 233 target
gauges. Additional 143 target gauges, where a well-performed inundation model could not be
applied, typically due to very limited ground truth data or highly irregular flood pattern, were
managed by the system but alerts were sent without inundation maps. In total Google’s flood
warning system covered a flood-prone area of more than 287,000 km2 with a population close to
245,000,000 (Table S1). Figure 5 and table S1 provide details on the target gauges and AOIs
geographical distributions, stage forecast and inundation model type, maximal lead time,
watershed area, AOI area and estimated population size.
Stream gauge stage data for the monsoon season, i.e., June 1 to October 31, were obtained at
hourly resolution from CWC and BWDB. IMERG (Early Run) precipitation data were obtained
from NASA and averaged in space and time to produce watershed-averaged hourly data.
Historical records for 2014-2020 were used to train the stage forecast model, which was then
used operationally in 2021 to provide forecasts using real-time data. As the LSTM models resulted
in improved forecast skills compared to the Linear models (see section 3.1 below) they were used
for stage forecasting for all target gauges except two, where LSTM performances were low. The
specific configurations of the operational models are presented in Table 1.


Table 1. Stage forecast operational model configuration during 2021 monsoon season in India and
Bangladesh
 Stage    forecast   Number      of   Input                         Output                        Maximal      Comments
 model               target gauges                                                                lead-time

 Linear              2                - Hourly water stages for     Forecast stage at the         18 hours     Model is optimized for
                                      the past 72 hours for the     target gauge for a given      (Table S1)   each hourly lead time
                                      target and upstream           hourly lead time between                   up to the maximal lead
                                      gauges (typically 2-5         the forecast time and                      time and for each
                                      gauges)                       forecast time + maximal                    target          gauge
                                                                    lead time                                  separately

 LSTM                165              - Hourly water stages for     Forecast stage at the         8-48 hours   - There are 128 cell
                                      the past 168 hours for        target gauge for all hourly   (Table S1)   states in the hindcast
                                      the target gauge and the      lead times between the                     and forecast LSTM
                                      past 240 hours for            forecast    time       and                 - Model is optimized for
                                      upstream           gauges     forecast time + maximal                    all hourly lead times up
                                      (typically 2-5 gauges)        lead time                                  to the maximal, which
                                      - Hourly mean areal                                                      is 48 hours for all
                                      precipitation for the past                                               gauges, and for all
                                      168 hours                                                                target gauges together




                                                                   18

## Page 19

The stage forecast models provide in real-time, at each hour, forecasts of hourly water stages
between the current timestamp and a future time, which is the gauge’s maximal lead time. In
addition, external forecasts for all 376 target gauges from the operational models of CWC and
BWDB were fed to the system each time they were available (typically, once or twice per day with
lead time between 12 and 120 hours). The forecasted stages were compared with the warning
thresholds to determine whether an alert should be issued. If so, the forecasts were propagated
to the inundation component to generate inundation maps.
The Thresholding and Manifold inundation models were applied to 174 and 59 target gauges,
respectively, covering AOIs ranging from 20 to 5,295 km2 (Figure 5, Table S1). The two models
computed inundation maps (with the Manifold model also computing inundation depth) at a 16x16
m2 spatial resolution, which were evaluated at a 64x64 m2 spatial resolution. The models were
trained based on historical flood events for 2016-2020 (a mean of 18 and a median of 4 events
per AOI) and utilized in real-time for 2021.
Alerts containing the forecasted change in water stage at the target gauge, the expected
inundation map and water depth maps, if available, were sent to several agencies, including
CWC, BWDB, and the Federation of the Red Cross and Red Crescent Societies. In cases where
flooding was sufficiently severe, alerts were also sent as push notifications to smartphones
situated in locations that were forecasted to be flooded. In total, about 115M notifications were
sent and have reached about 22M people (Figure 6). The notifications were sent in the local
language, where nine different languages were used for India and Bangladesh, specifically
English, Hindi, Bengali, Gujarati, Marathi, Tamil, Telugu, Kannada, and Malayalam.




Figure 6. Total notifications sent from July 8 to September 10, 2021 along the monsoon season (left) and
their distributions among states in India and Bangladesh (right).


As a demonstration of one flooding case we present in Figure 7 the system outputs for the flood
event in mid-August in Bihar. On August 11, close to midnight, a few gauges in Bihar presented
danger level alerts (Figure 7a). Specifically, the Hathidah target gauge had a forecast indicating

                                                  19

## Page 20

that on August 12, 22:00 the gauge level would reach the highest recorded stage of this gauge
(Figure 7b). The inundation water depth map (Figure 7c) covers an area of 533 km2 (compared
to 163 km2 at low river stages during the non-monsoon season). Also shown are photos from the
affected areas (Figure 7d,e) and an example to the alert as published by CWC for this event
(Figure 7f).




Figure 7. (a) Gauge alert map captured on August 11, 23:45, forecast for August 12, 22:00. Gauge colors
represent: below warning level (green), above warning level (orange), above danger level (red). (b) 42-hour
forecast (LSTM model) and observed river water stage for the Hathidah target gauge around the flood
event. (c) The inundation depth map (Manifold model) forecasted for the Hathidah gauge at August 11,
23:45 referring to August 12, 22:00 (these two times are marked as vertical dashed black lines in b). (d) A
photo taken during the flood on the way from Begusara to Patna. (e) A photo taken during the flood,
Hetanpur, Madhopur Panchayat in the Patna district. (f) Alert sent for the flood event and published by
CWC.




    3. Machine learning model evaluation

3.1. Stage forecast models evaluation
The stage forecast models presented in Section 2.2 are analyzed to assess their performances
and to gain insights about the importance of their inputs. Accordingly, four models are examined:
    ●   Linear model with past water stage input
    ●   Linear model with past water stage and past precipitation input


                                                    20

## Page 21

●   LSTM model with past water stage input
    ●   LSTM model with past water stage and past precipitation input
The Nash-Sutcliffe efficiency (NSE) and the persistent-NSE metrics are used to represent the
                                                     2                             2
                                ∑𝑛𝑛      𝑜𝑜    𝑐𝑐
                                 𝑖𝑖=1�𝑦𝑦𝑖𝑖 −𝑦𝑦𝑖𝑖 �            ∑𝑛𝑛      𝑜𝑜    𝑐𝑐
                                                               𝑖𝑖=1�𝑦𝑦𝑖𝑖 −𝑦𝑦𝑖𝑖 �
level of fit, defined as: 1 −                  𝑜𝑜 2
                                         𝑜𝑜 ����
                                                    and 1 −                  𝑝𝑝 2
                                                                                       , respectively, where 𝑛𝑛 is the series
                                ∑𝑛𝑛
                                 𝑖𝑖=1�𝑦𝑦𝑖𝑖 −𝑦𝑦 �              ∑𝑛𝑛      𝑜𝑜
                                                               𝑖𝑖=1�𝑦𝑦𝑖𝑖 −𝑦𝑦𝑖𝑖 �
                                                                                                                𝑝𝑝
length, 𝑦𝑦𝑖𝑖𝑜𝑜 is the ith observed stage data, 𝑦𝑦𝑖𝑖𝑐𝑐 is the ith computed stage data, and, 𝑦𝑦𝑖𝑖 is the last
observed stage data at the time of forecast. NSE compares the model’s sum of squared error to
the sum of squared error when the mean observation is used as the forecast value. Persistent-
NSE, on the other hand, uses the last observed data as the forecast value being compared
against.
A 1-year cross-validation scheme was applied, based on 2014-2020 data. Figure 8 presents the
distributions of NSE and Persistent-NSE for the 167 target gauges with an operational stage
forecast model (Table S1) and Table 2 provides their statistics.




Figure 8. Comparison of the NSE (a-c) and Persistent-NSE (d-f) between: the Linear models without and
with precipitation (a, d); LSTM without and with precipitation (b, e); and, Linear and LSTM with precipitation
(c, f), based on data from 2014-2020, for 167 target gauges in India and Bangladesh (Table S1). For a
better visualization, x-axis is limited to 0.8-1 for NSE and to 0-1 for Persistent-NSE (three gauges with
Persistent-NSE of the LSTM models between -0.9 and -0.3 are shown with X symbols). All analyzes were
done with a 1-year cross-validation scheme, based on 2014-2020 data, where the mean among the years
is presented.




                                                          21

## Page 22

Table 2. Median and range of metric values for the stage forecast and inundation models and median and
range of metric differences for compared models
                                                    NSE                                      Persistent-NSE
Stage forecast model                                Median           Range                   Median           Range
Linear without precipitation                        0.9839           0.8368-0.9988           0.5851           0.0830-0.9050
Linear with precipitation                           0.9847           0.8368-0.9989           0.5991           0.1842-0.9076
LSTM without precipitation                          0.9862           0.8444-0.9992           0.6608           -0.8824-0.9124
LSTM with precipitation                             0.9870           0.8508-0.9992           0.6708           -0.6079-0.9171
Linear with - without precipitation*                0.0001           -0.0033-0.0173          0.0033           -0.0328-0.1611
LSTM with - without precipitation*                  0.0005           -0.0048-0.0170          0.0153           -0.0710-0.5403
LSTM - Linear with precipitation*                   0.0017           -0.0175-0.0216          0.0635           -1.0971-0.2504


                                                    F1 1-year cross validation               F1 leave-extreme-out
Inundation model                                    Median           Range                   Median           Range
Thresholding                                        69.01            41.67-92.49             76.74            2.48-96.68
Manifold                                            69.12            36.91-91.36             76.27            10.36-95.46
Manifold - Thresholding*                            -1.31            -6.09-13.66             -1.79            -40.42-21.87
* Statistically significant (p-val<0.05) according to the Wilcoxon signed-rank test for the paired samples



NSE metric values are very high for all target gauges and models, indicating in general very good
predictive skill. It should be noted that these high skills are not surprising given that we are
modeling large rivers with a typically slow response and that we use historic water stages as well
as upstream water stages as model inputs. The Persistent-NSE metric values are lower than
NSE, implying that forecasting with the last observed value achieves a significant improvement
over forecasting with the mean observation, and, consequently, results in a baseline that yields
lower scores of our models.
The metrics show an advantage of the LSTM model over the Linear model and of including
precipitation as a model input (Table 2), and according to the Wilcoxon signed-rank test for the
paired samples, all these comparisons are statistically significant. For 95% of the target gauges,
the LSTM model achieves a better Persistent-NSE score than the Linear model. Including
precipitation data as input improved both the LSTM (89% of the gauges) and the Linear (65% of
the gauges) models.
Metric values of all models are positively correlated with watershed area, as can be seen in Figure
9, presenting the median Persistent-NSE for three bins of drainage area sizes. The variance
within the bin of the smallest watersheds (<10,000 km2) is the largest and the medians in this bin
do not significantly differ from the medians of the middle-size bin (p-val>0.1, based on Mood’s
median test); the two other median comparisons (largest watershed bin relative to the middle-size
bin and the smallest size bin) are significant (p-val<<0.01).


                                                                  22

## Page 23

Figure 9. Persistent-NSE medians for three bins of watershed drainage area sizes. Number of gauges in
the bins are 49, 54 and 42. Error bars are shown as the range of 10-90% quantiles in each bin. For a better
visuality, they are only shown for the LSTM with precipitation model. For all four models the median of the
largest bin is significantly different than the median of the middle bin and the smallest bin (p-val<0.001,
based on Mood’s median test), while the difference between medians of the two smaller bins is insignificant
(p-val>0.1).



3.2. Inundation models evaluation
The evaluation of the ML inundation models is done in two steps. First, we present a comparison
of the Hydraulic model and the Thresholding model. This step was important for benchmarking
the ML models against more classical solutions. The F1 metric, which is the harmonic mean of
the precision and recall, is used for evaluation, where the dry/wet classification of each pixel in
the AOI is examined and the wet pixels are taken as positive. Since the Hydraulic model requires
substantial manual work and heavy computation, the comparison was limited to 11 AOIs.
The two models (Section 2.3) were trained with flood events from 2016-2019 and validated with
different events from 2020. Table 3 shows the validation F1 scores achieved on the AOIs for each
model, with the best score for each AOI in bold. The Thresholding model outperforms the
Hydraulic model on 9 of the 11 AOIs. In addition, the Thresholding model requires significantly
less computation and manual calibration effort than the Hydraulic model. Therefore, it was
decided not to include the Hydraulic model in the operational system.




                                                    23

## Page 24

Table 3. F1-scores for selected AOIs

AOI                Hydraulic model     Thresholding model

Guwahati           83.60%              85.20%

Gandhighat         72.00%              78.90%

Goalpara           72.20%              81.20%

Ayodhya            73.00%              75.10%

Tezpur             82.70%              87.00%

Neamatighat        68.40%              76.90%

Kahalgaon          65.00%              76.70%

Basua              52.90%              56.80%

Turtipar           70.60%              67.90%


Gangpur Siswan     68.90%              66.60%

Balia              65.90%              73.60%

Average            70.47%              75.08%



In the second step, we evaluate the Thresholding and Manifold models for all 126 AOIs with DEM
(i.e., both models can be applied), based on flood events from 2016-2020; in these years there
are a total of 4815 flood events across all the AOIs (38 flood events on average per AOI). The
median F1 (across years) is computed for each AOI, using a 1-year cross-validation scheme
(Figure 10a). In addition, we applied a “leave-extreme-out” validation procedure to estimate the
model’s skill at accurately computing the inundation map for large unprecedented flood events
that exceed water levels in the training sample. In this procedure the training data set includes all
events except the one with the highest recorded stage as well as all flood events whose stage
differs from the highest recorded stage by less than 30 cm. The trained model is then validated
on the highest flood event (Figure 10b). Table 2 provides the statistics of the F1 metric for the two
inundation models and their comparison.




                                                  24

## Page 25

Figure 10. Comparison of the F1 metric between the Thresholding and Manifold inundation models for (a)
1-year cross-validation and (b) leave-extreme-out, based on data from 2016-2020, for 126 AOIs India and
Bangladesh.


The F1 metric has a narrower range for the cross-validation scheme, compared to the leave-
extreme-out (Table 2). The Thresholding model achieves better metric values than the Manifold
model in a majority of AOIs (70% and 57% for the 1-year cross-validation and leave-extreme-out
analyses, respectively) and the median of the F1 metric differences (Thresholding-Manifold), for
both cases, are statistically significant according to the Wilcoxon signed-rank test for the paired
samples (Table 2).




   4. Discussion
This paper presents Google’s operational flood warning system, already deployed in India and
Bangladesh and planned to be further extended to other countries across the globe. It also
presents ML models that are used in this operational framework for stage forecasting and for
inundation mapping.
The benefit provided by the flood warning system to the region during the 2021 monsoon season
was the relatively high temporal (hourly) and spatial (16-meter) resolution of the flood alerts for
lead times ranging over 8-48 hours and over a large spatial extent (287,000 km2 AOI area, Figure
5, Table S1). Approximately 115M flood alerts were sent to affected populations (Figure 6) and
reached about 22M people. The accuracy metrics for both river stage and flood inundation area
indicate good performance metrics (NSE and Persistent-NSE medians for the LSTM with
precipitation stage forecast model are 0.99 and 0.69, respectively; F1 for cross-validation and
extreme-leave-out are 69% and 76%, respectively; Figures 8 and 10).




                                                  25

## Page 26

The ability to compare performance to other benchmarks is limited, as we can only do so with the
few published operational framework metrics. One of these studies by Zalenski et al. (2017)
evaluates the US National Weather Service stage forecast models for 51 stream gauges in Iowa,
US. They report root mean square error of water stage with medians of 0.3 and 0.5 meter (for
below and above flood stage classes, respectively) for a lead time of 24 hours; increasing lead
time to 48 hours increased these medians by 0.1 meters. The median of the root mean square
error of the stage forecast models used in the present system are 0.1 and 0.2 meter for lead times
of 24 and 48 hours, respectively. Although the errors are not fully comparable since these
watersheds differ from those analyzed in Zalenski et al. (2017), they provide a good indication on
their level of accuracy. The current paper presents accuracy metrics for operational stage forecast
and inundation models for 167 and 126, respectively, stream gauges in India and Bangladesh
and thus contributes to reducing the lack of information on operational models’ performance and
can be further used for evaluating other operational systems.


One of the challenges in operational flood forecasts is turning forecasts into effective warnings.
Pagano et al. (2014) discussed this challenge and presented the following concerns: “Is the
intended audience receiving the forecasts? Is the information being understood? Is the
information being used to make the right decisions?”. Regarding the second point, experience
gained from Google’s system demonstrates the importance of using the local language for the
alerts, in accordance with Perera et al. (2020) who suggest community-specific warning
messages composed by their recipients. Perera et al. (2020) also emphasize the importance of
targeted warnings, as opposed to warnings that are communicated to the entire population, which
is the approach taken here. Substantial efforts are put into finding effective ways to communicate
flood alerts; for example, by providing alerts at the local languages, accompanying the alerts with
visual explanations, and investigating what text the alerts should include to make them easier to
understand. Two more directions are being explored for the presented system with respect to
alert efficacy. The first will allow individuals to define specific locations they are interested in (such
as their village) and receive more detailed information about those locations. The second
concerns forecasting river stages at longer lead times, even at the cost of increased uncertainty,
which can be used to drive longer-term decisions; however, communicating such information is
an ongoing challenge.


ML methods are an integral and critical part of the river stage forecasting and flood inundation
models. For stage forecasts, it has already been shown that LSTMs outperform standard

                                                   26

## Page 27

hydrological models not just for gauged basins but also for ungauged basins (Kratzert et al.,
2019a, 2019b), and even for extreme out-of-training events (Frames et al., 2021). For inundation
modeling, a comparison of the two ML-based inundation models with the physics-based hydraulic
model found the ML models exhibited higher accuracy (Table 1). Another advantage of ML
models is that they require less manual per-gauge work, thus enabling expansion to a larger
coverage area. Indeed, it is generally easier to apply ML models to a new basin compared to a
process-based model: for example, Nevo et al., 2020, compared the hydraulic model and an ML
inundation model and showed that on average, the hydraulic model requires about 8 times more
manual work; this is a result of the need for gauge-specific parameter calibration in almost all
process-based models (see Nearing et al., 2020 for some discussion).
On the other hand, there are potential drawbacks in ML models that need to be considered. These
models rely solely on the data and thus require large, representative records to reach a sufficient
performance. Though one might expect that process-based models would be more resilient to
data limitations compared to ML models, due to the explicit process representation and the
physical meaning of some of their parameters (e.g., saturated hydraulic conductivity), in practice,
there is no indication for such advantage. In fact, many of the process-based parameters are
scale-dependent (Beven, 1995); their use in the model is not straightforward, and generally needs
to be calibrated for reliable model performance. Furthermore, Moshe et al. (2020) presents an ML
hydrological model that can be trained with short records. In the present study we show that good
performance of the ML models is achieved for the analyzed basins with six to seven years of
training data, a historical record length that can be expected to be available in many other
locations.


Google’s flood warning system in its present form is designed for large gauged rivers. In the
future, we plan on extending the system to accomplish two additional goals:
Ungauged basins: Prediction in ungauged basins is one of the main challenges in hydrological
sciences (Sivapalan et al., 2003), and despite significant research activity and advances in this
direction, robust and reliable flood predictions in ungauged basins are still lacking (Hrachowitz et
al., 2013). The flood warning system presented here focuses on gauged basins and relies on past
measurements from the target stream gauges, both for training and for real-time model input.
Extending the system to ungauged locations implies that precipitation becomes the most
dominant input. Moreover, in this case the models cannot be optimized to the target basins.
Although these are major obstacles, encouraging results from recent studies with a similar LSTM



                                                27

## Page 28

model (Kratzert et al., 2019a) have shown that relatively good prediction can be achieved in
ungauged basins when the model is trained on gauges from other locations in the region.
Flash floods and small-to-medium-sized basins: The system described in this paper was
developed for floods in large rivers. We aim to expand the technique to small-to-medium basins
(< 1,000 km2) and to handle flash floods, which appear only a few hours following an intense
storm (Borga et al., 2011). This extension implies a much faster response, which in turn implies
less information in the past stage data and more weight to be put on forcing input data, most
importantly precipitation. Furthermore, uncertainties in precipitation data might significantly affect
the flood forecasts and must be taken into account (Borga et al., 2011).




   5. Conclusions
Operational flood warning systems can save lives and reduce risks and damages. Google’s
system was developed to provide accurate and effective warnings for floods in large gauged rivers
where a dense population is located. After operational deployment in India and Bangladesh, the
following conclusions can be drawn:
   ●   During monsoon 2021 the system provided over 100 million flood alerts directly to
       individuals who were located in the flooded areas, as well as to relevant agencies.
   ●   Two ML models are used for river water stage forecast: Linear and LSTM. The LSTM
       model was significantly better than the Linear model (0.67 vs. 0.60 medians of Persistent-
       NSE) and therefore was the one used operationally in 2021 for 165 out of 167 target
       gauges.
   ●   The input to the stage forecast models was the past observed water stage at the target
       gauge (168 hours for the LSTM model) and a few upstream gauges (240 hours for the
       LSTM model). Adding past precipitation data (hourly mean areal precipitation for the past
       168 hours from IMERG early run) slightly improved model performance and therefore was
       used operationally.
   ●   Two ML models (Thresholding and Manifold) were developed for inundation mapping.
       Furthermore, the Manifold model, using DEM data, additionally provides forecasts of water
       depth in inundation areas, which is considered crucial information for the affected
       individuals. The Thresholding model was found to outperform the physics-based hydraulic
       model and requires significantly less manual effort and computational resources which
       allow its application on a large scale. The Thresholding model also has a higher skill


                                                 28

## Page 29

compared to the Manifold model although the distribution of their F1 metric is close (F1
    medians of 69 and 76% in leave-1-year cross-validation leave-extreme-out schemes).
    Both models were applied operationally during 2021.
●   Continually improving the effectiveness of flood alerts is an important and ongoing
    challenge. Feedback from people in the flooded regions has helped increase alert
    effectiveness. For example, we found that it was important to provide the alerts in the local
    language, and to notify of the expected change in water stage (and whether it is expected
    to rise or fall) rather than the absolute stage.
●   The literature lacks performance results from operational flood warning systems. Such
    results could contribute to developing common scientific knowledge and improving flood
    warning systems. We hope that the results presented in this study will be helpful for future
    studies assessing operational systems.




                                              29

## Page 30

Code availability
Software was developed at Google and the code is proprietary.


Data availability
Hourly stage data were received from the Central Water Commission (CWC), India, and the
Bangladesh Water Development Board (BWDB). These data are government property and cannot
be distributed. Precipitation data were obtained from the National Aeronautics and Space
Administration (NASA) at https://gpm.nasa.gov/data/imerg (product: GPM IMERG Early
Precipitation L3 Half Hourly 0.1 degree x 0.1 degree V06, GPM_3IMERGHHL 06). Historical flood
extent data was derived from Sentinel-1 SAR GRD data, which is publicly available on Google
Earth Engine (Image Collection COPERNICUS/S1_GRD).


Acknowledgments
Many people participated in researching, developing, and deploying Google's flood forecasting
system. We would like to particularly thank Aaron Yonas, Abhishek Modi, Aditi Bansal, Adrien
Amar, Ajai Tirumali, Anshul Soni, Asmita Metrewar, Bernd Steinert, Bradley Goldstein, Brett Allen,
Gopalan Sivathanu, Jason Clark, Joanne Syben, Karan Agarwal, Kartik Murthy, Kay Zhu, Lei He,
Manan Singhi, Mark Duchaineau, Matt Manolides, Mor Schlesinger, Novita Mayasari, Paul
Merrell, Rhett Stucki, Ruha Devanesan, Sandeep Kotresh, Saurabh Rathi, Sergey Shevchenko,
Slava Salasin, Stacie Chan, Subramaniam Thirunavukkarasu, Tal Cohen, Tom Small, Tomer
Shefet, and Zhouliang Kang for their contributions.
We thank the Central Water Commission (CWC), India, and the Bangladesh Water Development
Board (BWDB) for providing data and for their collaboration.




                                               30

## Page 31

References
Alfieri, L., Cohen, S., Galantowicz, J., Schumann, G.J., Trigg, M.A., Zsoter, E., Prudhomme, C.,
  Kruczkiewicz, A., de Perez, E.C., Flamig, Z. and Rudari, R., 2018. A global network for
  operational flood risk reduction. Environmental science & policy, 84, pp.149-158.
de Almeida, G.A., Bates, P., Freer, J.E. and Souvignet, M., 2012. Improving the stability of a
  simple formulation of the shallow water equations for 2‐D flood modeling. Water Resources
  Research, 48(5).
Ben-Haim, Z., Anisimov, V., Yonas, A., Gulshan, V., Shafi, Y., Hoyer, S., Nevo, S. 2019.
  Inundation modeling in data scarce regions. Neural Information Processing Systems
  (NeurIPS), Artificial Intelligence for Humanitarian Assistance and Disaster Response
  workshop.
Beven, K., 1995. Linking parameters across scales: subgrid parameterizations and scale
  dependent hydrological models. Hydrological processes, 9(5‐6), pp.507-525.
Bhatt, C.M., Rao, G.S., Diwakar, P.G. and Dadhwal, V.K., 2017. Development of flood inundation
  extent libraries over a range of potential flood levels: a practical framework for quick flood
  response. Geomatics, Natural Hazards and Risk, 8(2), pp.384-401.
Blöschl, G., Hall, J., Viglione, A., Perdigão, R.A., Parajka, J., Merz, B., Lun, D., Arheimer, B.,
  Aronica, G.T., Bilibashi, A. and Boháč, M., 2019. Changing climate both increases and
  decreases European river floods. Nature, 573(7772), pp.108-111.
Bogner, K. and Pappenberger, F., 2011. Multiscale error analysis, correction, and predictive
  uncertainty estimation in a flood forecasting system. Water Resources Research, 47(7).
Borga, M., Anagnostou, E.N., Blöschl, G. and Creutin, J.D., 2011. Flash flood forecasting, warning
  and risk management: the HYDRATE project. Environmental Science & Policy, 14(7), pp.834-
  844.
Chang, L.C., Amin, M.Z.M., Yang, S.N. and Chang, F.J., 2018. Building ANN-based regional
  multi-step-ahead flood inundation forecast models. Water, 10(9), p.1283.
Chu, H., Wu, W., Wang, Q.J., Nathan, R. and Wei, J., 2020. An ANN-based emulation modelling
  framework for flood inundation modelling: Application, challenges and future directions.
  Environmental Modelling & Software, 124, p.104587.
Devlin, J., Chang, M.W., Lee, K. and Toutanova, K., 2019. BERT: Pre-training of deep
  bidirectional transformers for language understanding. Proceedings of the 2019 Conference of
  the North American Chapter of the Association for Computational Linguistics: 1, pp. 4171-
  4186, 2019.


                                               31

## Page 32

EM-DAT: https://www.emdat.be/, last access: 10 October 2021.
Emerton, R.E., Stephens, E.M., Pappenberger, F., Pagano, T.C., Weerts, A.H., Wood, A.W.,
   Salamon, P., Brown, J.D., Hjerdt, N., Donnelly, C. and Baugh, C.A., 2016. Continental and
   global scale flood forecasting systems. Wiley Interdisciplinary Reviews: Water, 3(3), pp.391-
   418.
Feng, D., Fang, K. and Shen, C., 2020. Enhancing streamflow forecast and extracting insights
   using long‐short term memory networks with data integration at continental scales. Water
   Resources Research, 56(9), p.e2019WR026793.
Gauch, M., Kratzert, F., Klotz, D., Nearing, G., Lin, J. and Hochreiter, S., 2021. Rainfall–runoff
   prediction at multiple timescales with a single Long Short-Term Memory network. Hydrology
   and Earth System Sciences, 25(4), pp.2045-2062.
Georgakakos, K.P., 2018. Overview of the Global Flash Flood Guidance System and Its
   Application Worldwide. WMO Bulletin, 67(1), pp.37-42.
Klotz, D., Kratzert, F., Gauch, M., Keefe Sampson, A., Brandstetter, J., Klambauer, G., Hochreiter,
   S. and Nearing, G., 2021. Uncertainty Estimation with Deep Learning for Rainfall–Runoff
   Modelling. Hydrology and Earth System Sciences Discussions, pp.1-32.
Hallegatte, S., 2012. A cost effective solution to reduce disaster losses in developing countries:
   hydro-meteorological services, early warning, and evacuation. The World Bank.
He, K., Zhang, X., Ren, S., and Sun, J. Deep residual learning for image recognition. Proc. IEEE
   Conf. on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770-778.
Hrachowitz, M., Savenije, H.H.G., Blöschl, G., McDonnell, J.J., Sivapalan, M., Pomeroy, J.W.,
   Arheimer, B., Blume, T., Clark, M.P., Ehret, U. and Fenicia, F., 2013. A decade of Predictions
   in Ungauged Basins (PUB)—a review. Hydrological sciences journal, 58(6), pp.1198-1255.
Hsu, K.L., Gupta, H.V. and Sorooshian, S., 1995. Artificial neural network modeling of the rainfall‐
   runoff process. Water resources research, 31(10), pp.2517-2530.
Hu, R., Fang, F., Pain, C.C. and Navon, I.M., 2019. Rapid spatio-temporal flood prediction and
   uncertainty quantification using a deep learning method. Journal of Hydrology, 575, pp.911-
   920.
Huffman, G., Bolvin, D., Braithwaite, D., Hsu, K., Joyce, R. and Xie, P., 2014. Integrated multi-
   satellite retrievals for GPM (IMERG), version 4.4. NASA’s Precipitation Processing Center.
Jian, J., Ryu, D., Costelloe, J.F. and Su, C.H., 2017. Towards hydrological model calibration using
   river level measurements. Journal of Hydrology: Regional Studies, 10, pp.95-109.
Jonkman, S.N., 2005. Global perspectives on loss of human life caused by floods. Natural
   hazards, 34(2), pp.151-175.

                                                32

## Page 33

Kabir, S., Patidar, S., Xia, X., Liang, Q., Neal, J. and Pender, G., 2020. A deep convolutional
   neural network model for rapid prediction of fluvial flood inundation. Journal of Hydrology, 590,
   p.125481.
Klotz, D., Kratzert, F., Gauch, M., Sampson, A.K., Klambauer, G., Hochreiter, S. and Nearing, G.,
   2020. Uncertainty Estimation with Deep Learning for Rainfall-Runoff Modelling. arXiv preprint
   arXiv:2012.14295.
Krajewski, W.F., Ceynar, D., Demir, I., Goska, R., Kruger, A., Langel, C., Mantilla, R., Niemeier,
   J., Quintero, F., Seo, B.C. and Small, S.J., 2017. Real-time flood forecasting and information
   system for the state of Iowa. Bulletin of the American Meteorological Society, 98(3), pp.539-
   554.
Kratzert, F., Klotz, D., Brenner, C., Schulz, K. and Herrnegger, M., 2018. Rainfall–runoff modelling
   using long short-term memory (LSTM) networks. Hydrology and Earth System Sciences,
   22(11), pp.6005-6022.
Kratzert, F., Klotz, D., Herrnegger, M., Sampson, A.K., Hochreiter, S. and Nearing, G.S., 2019a.
   Toward improved predictions in ungauged basins: Exploiting the power of machine learning.
   Water Resources Research, 55(12), pp.11344-11354.
Kratzert, F., Klotz, D., Shalev, G., Klambauer, G., Hochreiter, S. and Nearing, G., 2019b. Towards
   learning universal, regional, and local hydrological behaviors via machine learning applied to
   large-sample datasets. Hydrology & Earth System Sciences, 23(12).
Lehner, B., Verdin, K. and Jarvis, A., 2008. New global hydrography derived from spaceborne
   elevation data. Eos, Transactions American Geophysical Union, 89(10), pp.93-94.
McFeeters, S.K., 2013. Using the normalized difference water index (NDWI) within a geographic
   information system to detect swimming pools for mosquito abatement: a practical approach.
   Remote Sensing, 5(7), pp.3544-3561.
McMillan, H.K. and Westerberg, I.K., 2015. Rating curve estimation under epistemic uncertainty.
   Hydrological Processes, 29(7), pp.1873-1882.
Mosavi, A., Ozturk, P. and Chau, K.W., 2018. Flood prediction using machine learning models:
   Literature review. Water, 10(11), p.1536.
Moshe, Z., Metzger, A., Elidan, G., Kratzert, F., Nevo, S. and El-Yaniv, R., 2020. Hydronets:
   Leveraging river structure for hydrologic modeling. arXiv preprint arXiv:2007.00595.
Nanda, T., Sahoo, B. and Chatterjee, C., 2019. Enhancing real-time streamflow forecasts with
   wavelet-neural network based error-updating schemes and ECMWF meteorological
   predictions in Variable Infiltration Capacity model. Journal of Hydrology, 575, pp.890-910.



                                                33

## Page 34

Nearing, G.S., Kratzert, F., Sampson, A.K., Pelissier, C.S., Klotz, D., Frame, J.M., Prieto, C. and
   Gupta, H.V., 2020. What role does hydrological science play in the age of machine learning?.
   Water Resources Research, p.e2020WR028091.
Nevo, S., Elidan, G., Hassidim, A., Shalev, G., Gilon, O., Nearing, G., and Matias, Y., ML-based
   flood forecasting: Advances in scale, accuracy and reach. NeurIPS Artificial Intelligence for
   Humanitarian       Assistance       and      Disaster       Response        Workshop,        2020;
   https://arxiv.org/abs/2012.00671.
Ocio, D., Le Vine, N., Westerberg, I., Pappenberger, F. and Buytaert, W., 2017. The role of rating
   curve uncertainty in real‐time flood forecasting. Water Resources Research, 53(5), pp.4197-
   4213.
OpenCV                                                                                       floodFill:
   https://docs.opencv.org/3.4/d7/d1b/group__imgproc__misc.html#gaf1f55a048f8a45bc338358
   6e80b1f0d0, last access: 29 September 2021.
OpenCV                                                                                 findContours:
   https://docs.opencv.org/3.4/d3/dc0/group__imgproc__shape.html#ga17ed9f5d79ae97bd4c7c
   f18403e1689a, last access: 29 September 2021.
Pagano, T.C., Wood, A.W., Ramos, M.H., Cloke, H.L., Pappenberger, F., Clark, M.P., Cranston,
   M., Kavetski, D., Mathevet, T., Sorooshian, S. and Verkade, J.S., 2014. Challenges of
   operational river forecasting. Journal of Hydrometeorology, 15(4), pp.1692-1707.
Pappenberger, F., Stephens, E., Thielen, J., Salamon, P., Demeritt, D., Van Andel, S.J.,
   Wetterhall, F. and Alfieri, L., 2013. Visualizing probabilistic flood forecast information: expert
   preferences and perceptions of best practice in uncertainty communication. Hydrological
   Processes, 27(1), pp.132-146.
Perera, D., Agnihotri, J., Seidou, O. and Djalante, R., 2020. Identifying societal challenges in flood
   early warning systems. International Journal of Disaster Risk Reduction, 51, p.101794.
Schumann, G.J.P. and Moller, D.K., 2015. Microwave remote sensing of flood inundation. Physics
   and Chemistry of the Earth, Parts A/B/C, 83, pp.84-95.
Shamir, E., Georgakakos, K.P., Spencer, C., Modrick, T.M., Murphy, M.J. and Jubach, R., 2013.
   Evaluation of real-time flash flood forecasts for Haiti during the passage of Hurricane Tomas,
   November 4–6, 2010. Natural hazards, 67(2), pp.459-482.
Shrestha, M.S., Grabs, W.E. and Khadgi, V.R., 2015. Establishment of a regional flood
   information system in the Hindu Kush Himalayas: challenges and opportunities. International
   Journal of Water Resources Development, 31(2), pp.238-252.



                                                 34

## Page 35

Sikder, M.S. and Hossain, F., 2019. Improving operational flood forecasting in monsoon climates
   with bias-corrected quantitative forecasting of precipitation. International Journal of River Basin
   Management, 17(4), pp.411-421.
Sivapalan, M., Takeuchi, K., Franks, S.W., Gupta, V.K., Karambiri, H., Lakshmi, V., Liang, X.,
   McDonnell, J.J., Mendiondo, E.M., O'connell, P.E. and Oki, T., 2003. IAHS Decade on
   Predictions in Ungauged Basins (PUB), 2003–2012: Shaping an exciting future for the
   hydrological sciences. Hydrological sciences journal, 48(6), pp.857-880.
Teng, J., Jakeman, A.J., Vaze, J., Croke, B.F., Dutta, D. and Kim, S., 2017. Flood inundation
   modelling: A review of methods, recent advances and uncertainty analysis. Environmental
   Modelling & Software, 90, pp.201-216.
Tiwari, M.K. and Chatterjee, C., 2010. Development of an accurate and reliable hourly flood
   forecasting model using wavelet–bootstrap–ANN (WBANN) hybrid approach. Journal of
   Hydrology, 394(3-4), pp.458-470.
Torres, R., Snoeij, P., Geudtner, D., Bibby, D., Davidson, M., Attema, E., Potin, P., Rommen, B.,
   Floury, N., Brown, M. and Traver, I.N., Deghaye P., Duesmann B., Rosich B., Miranda N.,
   Bruno C., L'Abbate M., Croci R., Pietropaolo A., Huchler M., Rostan F., 2012. GMES Sentinel-
   1   mission.   Remote     Sensing     of   Environment,    120,    pp.9-24.   ISSN    0034-4257,
   https://doi.org/10.1016/j.rse.2011.05.028.
UNISDR, CRED, 2015. The human cost of natural disasters: A global perspective.
Welles, E. and Sorooshian, S., 2009. Scientific verification of deterministic river stage forecasts.
   Journal of Hydrometeorology, 10(2), pp.507-520.
Werner, M., Cranston, M., Harrison, T., Whitfield, D. and Schellekens, J., 2009. Recent
   developments in operational flood forecasting in England, Wales and Scotland. Meteorological
   Applications: A journal of forecasting, practical applications, training techniques and modelling,
   16(1), pp.13-22.
World Meteorological Association, 2013. The global climate 2001–2010: A decade of climate
   extremes, summary report. Geneva, Switzerland: WMO, 16p.
World Bank 2015, Proceedings of the regional flood early warning system workshop (English).
   Washington,                 D.C.:                  World              Bank                 Group.
   http://documents.worldbank.org/curated/en/431281468000591916/Proceedings-of-the-
   regional-flood-early-warning-system-workshop
Xiang, Z. and Demir, I., 2020. Distributed long-term hourly streamflow predictions using deep
   learning–A case study for State of Iowa. Environmental Modelling & Software, 131, p.104761.



                                                 35

## Page 36

Xiang, Z., Yan, J. and Demir, I., 2020. A rainfall‐runoff model with LSTM‐based sequence‐to‐
  sequence learning. Water resources research, 56(1), p.e2019WR025326.
Zalenski, G., Krajewski, W.F., Quintero, F., Restrepo, P. and Buan, S., 2017. Analysis of national
  weather service stage forecast errors. Weather and Forecasting, 32(4), pp.1441-1465.




                                               36

## Page 37

Supplementary:
Table S1. Target gauge table
                                      Stage      Maximal                     Estimated
                                     forecast   lead time    Inundation    drainage area Approximated
  Country       Target gauge name     model      [hours]       model           (km2)*    AOI area (km2) Population**
Bangladesh   Aricha                 LSTM               36 Manifold                   N.A           593       567,284
Bangladesh   B. Baria               LSTM               24 Manifold                   N.A          1,410    2,034,543
Bangladesh   Badarganj              None                    Thresholding             N.A          2,342    2,327,125
Bangladesh   Baghabari              LSTM               24 Manifold                14,677          1,844    1,976,199
Bangladesh   Bahadurabad            LSTM               24 Manifold               514,366          1,411    1,262,166
Bangladesh   Ballah                 None                    Thresholding           1,261           438       267,013
Bangladesh   Bandarban              None                    Thresholding           2,284           511       111,177
Bangladesh   Bhagyakul              LSTM               48 Manifold             1,485,848           599       567,687
Bangladesh   Bhairabbazar           None                    Manifold              64,644          1,568    2,115,689
Bangladesh   Bhusirbandar           LSTM               12 Thresholding             2,128           799       809,088
Bangladesh   Bogra                  LSTM               12 None                       N.A          1,807    2,319,232
Bangladesh   C-Nawabganj            LSTM               36 Thresholding            11,518           498       599,141
Bangladesh   Chakrahimpur           LSTM               24 Thresholding             2,940          1,649    1,526,251
Bangladesh   Chandpur               LSTM               18 Thresholding               N.A          2,182    2,477,365
Bangladesh   Chilmari               LSTM               24 Manifold               499,595          1,661    1,233,007
Bangladesh   Chiringa               None                    Thresholding           1,399           616       503,680
Bangladesh   Chuadanga              LSTM               24 None                       N.A          1,826    1,552,235
Bangladesh   Comilla                LSTM               12 Thresholding             2,399          1,542    2,991,986
Bangladesh   Dalia                  None                    Thresholding             N.A          1,280    1,172,841
Bangladesh   Demra                  LSTM               24 Thresholding             5,827           586     5,439,661
Bangladesh   Derai                  Linear             18 Manifold                   N.A           782       485,990
Bangladesh   Dinajpur               LSTM               18 Thresholding               N.A          1,030      956,292
Bangladesh   Dohazari               None                    Thresholding           2,595           763       903,966
Bangladesh   Durgapur               None                    Thresholding           2,359           601       427,028
Bangladesh   Goalondo               LSTM               40 Manifold             1,485,065          1,305      699,836
Bangladesh   Gorai-RB               LSTM               36 Thresholding               N.A           999     1,110,208
Bangladesh   Habiganj               None                    Thresholding             N.A          1,688    1,430,582
Bangladesh   Hardinge-RB            LSTM               36 Manifold               943,286          3,160    2,798,374
Bangladesh   Hatboalia              LSTM               36 None                       N.A           751       680,854
Bangladesh   Jagir                  LSTM               24 Thresholding               N.A           176       230,449
Bangladesh   Jamalpur               LSTM               24 Manifold                   N.A          1,161    1,262,725
Bangladesh   Jariajanjail           LSTM               18 Thresholding             5,866          1,432    1,205,846
Bangladesh   Jhikargacha            LSTM               24 Thresholding               N.A          3,703    3,591,774
Bangladesh   Kamalganj              None                    None                     999           209       108,361
Bangladesh   Kamarkhali             LSTM               36 Thresholding               N.A          1,427    1,123,444
Bangladesh   Kanaighat              LSTM               18 Thresholding             1,132           581       535,291
Bangladesh   Kaunia                 LSTM               12 Thresholding            11,815          1,394    1,819,088
Bangladesh   Kazipur                LSTM               36 Manifold                   N.A          1,123      703,653
Bangladesh   Khaliajuri             Linear             18 Manifold                12,853          2,601    1,759,885
Bangladesh   Kurigram               LSTM               18 Manifold                 5,698           981       955,712



                                                       37

## Page 38

Bangladesh   Lakhpur                None        Thresholding      4,415    1,252   1,659,968
Bangladesh   Lama                   None        Thresholding      1,014     328      60,326
Bangladesh   Lourergorh             None        Manifold          2,651     779     455,890
Bangladesh   Madaripur              LSTM   18 Thresholding          N.A    2,098   1,912,853
Bangladesh   Manu-RB                None        Thresholding      2,417     362     259,571
Bangladesh   Markuli                LSTM   24 Thresholding       36,397     636     148,373
Bangladesh   Mawa                   LSTM   48 Thresholding     1,487,929    725     723,767
Bangladesh   Meghna-Br              None        Manifold         69,871    1,019    667,495
Bangladesh   Mirpur                 LSTM   12 Thresholding        3,717     317    4,245,300
Bangladesh   Mohadevpur             LSTM   12 Thresholding        3,602    2,358   1,564,246
Bangladesh   Moulvibazar            None        Thresholding      3,548     140     144,055
Bangladesh   Mymensingh             LSTM   24 Manifold              N.A    2,772   1,526,419
Bangladesh   Nakuagaon              None        Thresholding        N.A     919     763,365
Bangladesh   Naogaon                LSTM   18 Thresholding        2,804    1,406   1,185,363
Bangladesh   Narayanhat             None        Thresholding        N.A     531     304,368
Bangladesh   Narsingdi              LSTM   18 Thresholding       69,147    1,017   2,010,874
Bangladesh   Nayarhat               LSTM   36 Thresholding          N.A    1,464   2,667,422
Bangladesh   Noonkhawa              LSTM   18 None                  N.A     698     619,363
Bangladesh   Panchagarh             None        None                N.A     885     661,449
Bangladesh   Panchpukuria           None        Thresholding        N.A     542     974,246
Bangladesh   Pankha                 LSTM   24 None              928,961     645     571,576
Bangladesh   Parshuram              None        Thresholding        N.A     394     643,409
Bangladesh   Phulbari               LSTM   18 Thresholding        1,997    1,129    988,645
Bangladesh   Rajshahi               LSTM   24 Thresholding      942,110    1,430   1,713,405
Bangladesh   Ramgarh                LSTM   12 Thresholding          941     556     514,524
Bangladesh   Rekabi-Bazar           LSTM   18 Thresholding        5,883      98     298,223
Bangladesh   Rohanpur               LSTM   36 Thresholding        2,640    1,364    920,436
Bangladesh   Sariakandi             LSTM   36 Manifold            4,998     738     185,334
Bangladesh   Sarighat               LSTM   12 Manifold              913     692     474,234
Bangladesh   Serajganj              LSTM   48 Manifold              N.A    1,638   1,220,822
Bangladesh   Sheola                 LSTM   36 Manifold           28,273    1,148   1,063,558
Bangladesh   Sherpur-Sylhet         LSTM   24 Manifold           35,440    1,186    587,419
Bangladesh   Singra                 LSTM   24 Thresholding        8,843    3,301   2,737,382
Bangladesh   Sunamganj              LSTM   18 Manifold            6,837     974     837,524
Bangladesh   Sureshswar             LSTM   18 Thresholding     1,488,507    837     758,470
Bangladesh   Sylhet                 LSTM   24 Thresholding        1,782     693    1,482,513
Bangladesh   Thakurgaon             None        None                N.A    1,246    938,490
Bangladesh   Tongi                  LSTM   24 Thresholding          N.A     708    1,554,189
India        Abu Road               None        Thresholding      1,600      42      55,888
India        Addoor                 None        None                855     179     595,258
India        ADKASTHALA             None        None                350      99      43,360
India        Agra (J.B.)            LSTM   30 None               49,052    1,285   2,751,465
India        Ahirwalia (Seasonal)   LSTM   16 Manifold            8,030     772    1,222,210
India        Akhuapada              None        Thresholding     10,385    1,398    947,603
India        Alipingal              None        None            141,230    1,412    922,657
India        Anandapur              LSTM   12 None                8,631     676     213,857


                                           38

## Page 39

India   Ankinghat             LSTM   30 Manifold          82,579    993     453,122
India   Anna Purna Ghat       LSTM   18 Manifold          19,181    252     322,594
India   Arangaly              None        None             1,407    492     334,144
India   Araria (seasonal)     LSTM   24 Thresholding       1,839    795     968,353
India   Arjunwad (Seasonal)   LSTM   18 Thresholding      12,717   1,043   1,048,360
India   Ashramam              None        Thresholding      412     180     394,423
India   Auralya               LSTM   42 Manifold         261,331   3,447   1,576,142
India   Avanigadda            None        Thresholding   258,544   1,323    516,331
India   Avershe               None        Thresholding      N.A     329      74,526
India   Ayilam                None        None              576     279     385,195
India   Ayodhya               LSTM   30 Manifold          87,830   2,323   1,260,512
India   B.K. Ghat             None        None            51,845   2,013    870,221
India   Badar Pur Ghat        LSTM   18 Manifold          25,622    386     337,858
India   Badatighat            LSTM   12 Manifold          33,953    543     219,958
India   Badlapur              None        None              986     747     841,877
India   Ballia                LSTM   42 Manifold         544,355   1,598    868,091
India   Balrampur             LSTM   18 Thresholding       8,541    964     843,789
India   Baltara               LSTM    8 Manifold          88,480   1,854   2,195,598
India   Bamni                 None        None            46,464    574     170,417
India   Banda                 LSTM   24 None              27,616    945     406,134
India   Bani                  LSTM   12 Thresholding       3,139   1,615   1,216,452
India   Bansi                 LSTM   18 Thresholding       9,709   2,043   2,199,467
India   Bantwal               None        Thresholding     3,394    561     435,586
India   Bareilly              LSTM   24 None              18,805   2,712   3,096,414
India   Baripada              None        None             1,803    611     310,998
India   Basti                 LSTM   24 Thresholding       3,009   1,863   1,910,436
India   Basua                 LSTM   12 Thresholding      61,900   1,836   1,381,831
India   Batpurwaghat          LSTM   12 None               7,741    828     599,725
India   Beki Road bridge      None        Thresholding    29,101    590     455,676
India   Belonia               None        None              840      17      16,880
India   Benibad               None        Thresholding     6,160    524     913,103
India   Bhadrachalam          None        None           280,505    250      88,427
India   Bhagalpur             LSTM   40 Thresholding     939,250    939     817,889
India   Bhandara              None        None            20,938    829     259,860
India   Bharuch               None        Thresholding    98,796   2,024    889,619
India   Bhikiasen             None        None             1,841    628      90,132
India   Bihubar               None        Thresholding     3,134     42      16,156
India   Birdghat              LSTM   24 Thresholding      21,892   1,379   2,055,849
India   Burhanpur             None        None             9,075   2,262    682,655
India   Buxar                 LSTM   42 Manifold         604,630   1,306    470,586
India   BYALADAHALLI          None        None             2,565   2,456   1,070,623
India   Chandradeepghat       LSTM   18 Thresholding        N.A    1,359   1,149,095
India   Chatia                LSTM   24 Thresholding      41,520   1,987   1,752,525
India   Chenimari             LSTM   24 Thresholding       5,383    673     255,124
India   Chhapra (Seasonal)    LSTM   18 Manifold         654,562    654     419,824
India   Chhatang Allahabad    LSTM   24 None             463,971    881    1,082,257


                                     39

## Page 40

India   Chillaghat             LSTM   16 Thresholding     356,642   4,115   2,880,671
India   Chinturu               None        None            20,466    449      30,285
India   Cholachguda            None        None             9,904   4,833    944,648
India   Chopan                 None        Thresholding    46,596   3,763   1,285,529
India   Chouldhowaghat         None        None            26,546   1,067    330,515
India   Colonelganj            None        None             2,114   1,191   1,092,992
India   Dabri                  LSTM   20 Thresholding      24,542    894     287,516
India   Dalmau                 LSTM   30 Thresholding      91,431   3,132   2,404,068
India   Daltenganj             None        Thresholding     8,210   2,448    836,918
India   Darauli                LSTM   42 Manifold         127,542    814     349,346
India   Delhi Rly Bridge       LSTM   24 Thresholding      36,990    705    9,855,478
India   Deongaon Bridge        None        None            52,845   4,608    900,227
India   Deoprayag (B)          None        None             7,646    273      33,057
India   Deoprayag (G)          None        None            18,777    540      55,197
India   Dhansa                 None        None            15,369    252    2,451,917
India   Dharamtul              LSTM   24 Thresholding      16,197    203      90,133
India   Dheng Bridge           None        Thresholding     3,790    826    1,183,570
India   Dhengraghat            LSTM   24 Thresholding      10,160    680     718,193
India   Dholabazar             None        Thresholding    27,678   3,744    699,645
India   Dholpur                LSTM   30 None             138,123    904     297,924
India   Dhond                  None        None            11,660   3,082    759,942
India   Dhubri                 LSTM   36 Manifold         476,560   2,145   1,397,412
India   Dibrugarh              LSTM   24 Thresholding     344,000   1,970    577,427
India   Dighaghat (Seasonal)   LSTM   32 Manifold         844,020    916     642,069
India   Dillighat              None        None             1,330    144      48,221
India   Domohani               None        Thresholding     9,734   1,036    867,822
India   Dowlaiswaram           None        Thresholding   311,150   3,096   2,650,115
India   Dumariaghat            LSTM   24 Thresholding      41,164   1,430   1,818,890
India   Dummugudem             LSTM   12 None             279,745    568     128,091
India   Ekmighat               LSTM   36 Thresholding       9,014   1,426   2,777,031
India   Elginbridge            LSTM   24 Thresholding      81,873   3,107   2,142,534
India   Erinjipuzha            None        None              957     300     260,293
India   Etawah                 LSTM   36 Thresholding      98,715   1,927   1,418,882
India   Eturunagaram           None        None           270,600    946      54,583
India   Fatehgarh              LSTM   24 Manifold          40,096   1,727   1,208,749
India   Gajaraia               None        Thresholding      412     136      84,858
India   Gandhighat             LSTM   32 Manifold         848,000   1,246   2,373,882
India   Ganga Nagar            None        None             1,349     55      23,026
India   Gangahed W/L Station   None        None            33,934   2,058    522,569
        Gangpur Siswan
India   (Seasonal)             LSTM   30 Thresholding     129,132   1,253   1,466,395
India   Garhamukteshwar        None        Thresholding    29,709   2,777   1,787,526
India   Garrauli               None        None             6,291   5,140   1,189,707
India   Garudeshwar            None        Thresholding    87,892   2,256    549,753
India   Gaya                   None        None             3,250   3,129   4,065,934
India   Ghaighat               None        Thresholding     4,735   1,144    787,481



                                      40

## Page 41

India   Ghazipur                   LSTM   36 Manifold         524,023   1,743   1,013,486
India   Gheropara                  None        None             5,969   4,679   3,743,603
India   Ghugumari                  None        Thresholding     4,542    669     680,287
India   Gidhade                    None        None            54,750   2,195    569,969
India   Goalpara                   LSTM   36 Manifold         463,220   4,809   1,936,844
India   Gokak Falls                None        Thresholding     2,832   1,046    488,384
India   Golaghat                   LSTM   18 Thresholding       8,499    450     180,929
India   Golokganj                  LSTM   12 Thresholding      11,077    381     243,295
India   Govindapur                 None        Thresholding     4,564    867     544,829
India   Gunupur                    None        None             6,999    705     142,913
India   Guwahati                   LSTM   32 Thresholding     416,990   3,558   2,269,648
India   Hajipur (Seasonal)         LSTM   24 Thresholding      44,830    481     932,758
India   Haladi                     None        None              632     214     115,823
India   Hamirpur                   LSTM   18 Thresholding     276,789    394     158,585
India   Haora                      None        None              515     329     601,912
India   Haralahalli                None        Thresholding    14,647   4,258   1,080,379
India   Hardwar                    None        Thresholding    23,362   1,953   1,388,142
India   Harinkhola                 None        None            22,252    398     434,991
India   Hasimara                   None        None             3,958    539     291,688
India   Hathidah                   LSTM   36 Manifold         904,130   2,485   2,029,665
India   Hayaghat                   LSTM   16 Thresholding      12,973    574     798,224
India   Hetimpur                   None        None              794     736     939,763
India   Hoshangabad                None        None            45,083   4,699    977,415
India   Indrapuri                  None        None            66,910   2,836   2,589,271
India   Jagdalpur                  LSTM   18 Thresholding       7,384   2,672    592,651
India   Jagibhakatgaon             None        Manifold        17,874    666     311,737
India   Jai Nagar                  None        Thresholding     2,131    311     336,240
India   Jamshedpur                 None        None            12,742   2,318   1,801,680
India   Jamsholaghat               LSTM   12 Manifold          16,030     20       7,377
India   Japla                      LSTM   18 Thresholding      66,051    681     307,252
India   Jaunpur                    LSTM   18 None              18,032   2,601   2,765,957
India   Jaypur                     None        None             1,418    372     167,579
India   Jenapur                    LSTM   18 Thresholding      36,116   4,164   1,806,299
India   Jhanjharpur                None        Thresholding     3,658   3,020   4,488,994
India   Jhawa (Seasonal)           LSTM   24 Manifold          12,183    732     308,599
India   Jiabharali NT Road X-ing   None        Manifold        12,359    193      85,512
India   Joshimath                  None        None             4,508   3,466    131,963
India   Kachlabridge               LSTM   12 Manifold          33,446   1,037    557,146
India   Kadirganj                  None        None             1,634   1,110   1,761,508
India   Kahalgaon                  LSTM   36 Manifold         942,990   1,168    990,704
        KAILASHAHAR GDSQ
India   SITE                       None        Manifold         2,266    207     119,476
India   Kakardhari                 None        None             6,571    509     323,110
India   Kalampur                   None        Thresholding      405     112      82,055
India   KALATHUKADAVU              None        None              N.A     306     130,836
India   Kaleswaram                 LSTM   24 None             226,970    680      50,973



                                          41

## Page 42

India   Kallooppara         None        Thresholding      802     206     213,872
India   Kalpi               LSTM   24 Thresholding     264,251    673     239,503
India   KAMALPUR GDS SITE   None        None              642     158      71,477
India   Kampur              LSTM   24 Thresholding      12,504   3,701   1,637,417
India   Kamtaul             LSTM   12 Thresholding       4,416   1,329   1,829,731
India   Kanpur              LSTM   16 Thresholding      87,650   1,063   2,725,241
India   Karad               None        None             5,602   2,202    933,224
India   Karanprayag         None        None             2,294    555     100,167
India   Karathodu           None        None              898     740    1,346,135
India   Karnal              LSTM   24 None              13,681    680     335,985
India   Kashinagar          LSTM   12 Thresholding       7,957    861     240,042
India   Khadda              None        Thresholding    38,945    293     105,338
India   Khagaria            LSTM   30 Thresholding      12,985    321     504,280
India   Khowai              None        Thresholding     1,310    268     131,506
India   Kidangoor           None        Thresholding      744     312     417,394
India   Kinjer (Seasonal)   LSTM   12 Thresholding       4,578   1,834   2,110,899
India   Kodumudi            None        Thresholding    53,233    670     389,345
India   Koelwar             LSTM   24 Thresholding      71,000    862    1,067,508
India   Kokrajhar           None        Thresholding      815     557     276,646
India   KONDAZHY            None        Thresholding      N.A     280     230,329
India   Kopergaon           None        None             7,151   5,022   1,450,834
India   Kota City           None        None            27,366   4,485   1,799,150
India   Koteshwar           None        None             7,483    215      47,691
India   KOTTATHARA          None        Thresholding      N.A     217      36,224
India   Kuldah Bridge       None        None            23,384   8,650   2,905,985
India   Kumbidi             None        Thresholding     5,908    699     887,233
India   Kunavaram           LSTM   18 Manifold         284,880   1,315    120,232
India   Kuniyil             None        None             2,019    593     725,653
India   Kurnool             None        None            67,318    564     318,819
India   Kursela             LSTM   20 Manifold         100,864   1,202    652,674
India   Kuttyadi            None        None              354     353     469,754
India   Kuzhithurai         None        Thresholding      841      83     233,892
India   Lakhisarai          None        Manifold         2,628    177     261,234
India   Lalbegiaghat        LSTM   24 Manifold           6,900   4,013   1,212,281
India   Lucknow             None        None            10,503    625    2,325,756
India   Mahad               None        None              N.A    2,110    397,389
India   Malakkara           None        None             1,713    234     250,857
India   MANAKKAD            None        None              N.A     218     160,705
India   Manas NH Crossing   None        Thresholding    34,160    190     144,700
India   Mandla              None        None            13,059   2,595    416,398
India   Maner (Seasonal)    LSTM   16 Manifold          71,265    179     200,669
India   MANIKAL             None        None              N.A     295      64,848
India   Mankara             None        None             2,783    285     213,123
India   Mantralayam         None        Thresholding    64,868    278      80,264
India   Mathabhanga         LSTM   12 Thresholding       3,660   1,160   1,005,857
India   Mathanguri          None        None            28,684    156      45,561


                                   42

## Page 43

India   Mathani Road Bridge     None        Thresholding     1,340    693     348,983
India   Mathura (Prayagghat)    None        Thresholding    47,360   2,819   2,287,737
India   Matizuri                LSTM   12 Manifold           7,770    818     477,288
India   Mawi                    LSTM   24 Thresholding      16,127    756     614,825
India   Mekhliganj              LSTM   12 Thresholding      10,205    367     300,254
India   Melli                   None        None             5,555     20       6,674
India   Mirzapur                LSTM   42 None             485,277   1,635   2,072,428
India   Mohammad Ganj           None        None            11,216   1,090    635,008
India   Mohanpur                None        None             5,777   1,680   1,159,486
India   Moradabad               LSTM   12 Thresholding       6,914   1,773   2,545,136
India   Munger                  LSTM   36 Manifold         934,390   2,152   2,310,015
India   Musiri                  None        None            69,746   4,492   3,096,599
India   Naharkatia              LSTM   12 Thresholding       4,450   1,373    531,278
India   Nallammaranpatty        None        None             9,080   2,728   1,000,217
India   Namsai                  None        None             3,301    689     138,724
India   Nanded                  None        None            52,038   1,798   1,199,700
India   Nandkeshri              None        None              N.A    2,838     10,506
India   Nanglamoraghat          LSTM   20 Thresholding       2,965   1,613    704,622
India   Nanipalson              None        None              862     103      14,810
India   Naraj                   LSTM   24 Thresholding     133,230   5,295   4,301,525
India   Narasingpur             None        None            22,856   3,394    890,991
India   Narayanpur (Seasonal)   None        None             9,085   2,028   1,944,257
India   Nasik                   None        None              N.A    1,976   2,126,086
India   Nautghat                None        None            26,286   2,064    696,111
India   Neamatighat             LSTM   24 Thresholding     359,500   3,908    452,803
India   Neeleswaram             None        None             4,261    333     270,616
India   Neemsar                 None        None             4,330   1,281    820,037
India   Nellore Anicut          None        None            54,777    423     618,317
India   NH-31                   None        Thresholding     1,590    985     670,574
India   Nimapara                None        None           141,230    323     216,598
India   Nivali                  None        None              454     273      53,877
India   Numaligarh              LSTM   18 Thresholding      10,192    344     114,091
India   Nutanbazar              None        Thresholding      N.A    1,048    340,584
India   Odendurai               None        Thresholding      N.A     456     265,479
India   Ozerkheda               None        None              695     536     110,780
        Pagladiya N.T.Road X-
India   ING                     None        Thresholding      853     704     550,562
India   PALAKADAVU              None        Thresholding      N.A     444     498,415
India   Paliakalan              LSTM   12 Thresholding      17,676   1,545    566,451
India   PALLIPPADY              None        None              N.A     297     228,424
India   Paonata                 None        None            10,965    842     470,523
India   Passighat               None        Thresholding   305,000    588      27,725
India   Pattazhy                None        None             1,258    714    1,124,416
India   Pauni                   None        None            36,060   2,421    478,971
India   Pen                     None        None              N.A     179      48,556
India   Perumannu               None        None             1,159    812     785,241



                                       43

## Page 44

India   PERUVAMPADAM           None        None              1,440      48      13,591
India   Phaphamau              LSTM   12 None               96,704     565    1,480,879
India   Pudur                  None        None              1,313     367     284,972
India   Pulamanthole           None        None              1,031     356     385,577
India   PULLAKKAYAR            None        None                N.A     529     270,812
India   Purushottampu          LSTM   12 None                7,112     978     612,429
India   Puthimari N.H X-ING    None        Thresholding      1,473    1,066    456,962
India   Raibareli              LSTM   12 None                7,530    1,488    494,080
India   Rajghat                LSTM   18 Thresholding       18,615     825     591,800
India   Ram Munshi Bagh        None        Thresholding      5,514     427     797,376
India   Ramamangala            None        Thresholding      1,240     519     396,065
        Ranganadi NT-Road
India   Crossing               None        Thresholding      2,700     219      95,646
India   Rewaghat               LSTM   24 Thresholding       42,180     817     406,006
India   Rishikesh              None        Thresholding     21,893     180     247,120
India   Rosera                 LSTM   40 Thresholding        9,580     588     791,294
India   Rothak                 None        None              1,472     307      92,669
India   Runisaidpur            None        Thresholding      6,116     659    1,239,913
India   Safapora               None        None              9,249     177      98,301
India   Sahibganj (Seasonal)   LSTM   36 Manifold         1,045,250   2,074   1,874,395
India   SAKLESHPUR             None        Thresholding        N.A    1,074    176,936
India   Sakra                  LSTM   24 Thresholding          N.A    1,412   2,838,375
India   Salempur               None        None              3,343     526     579,988
India   Samastipur             LSTM   36 Thresholding        9,110     459     776,158
India   Samdoli (Seasonal)     None        None              2,020     409     308,426
India   Sangam                 None        Thresholding      4,168     233     188,249
India   SANOOR                 None        Thresholding        N.A     481     216,756
India   Santeguli              None        Thresholding      1,096     620     143,118
India   Sarangkheda            None        None             58,400    3,240   1,152,066
India   Savandapur             None        None              5,776    1,114    565,888
India   Seondha                None        None             16,701    3,480    881,488
India   Shahijina              None        Thresholding     44,185     933     230,444
India   Shardanagar            LSTM   24 Thresholding       18,553    1,992   1,113,116
India   Sikanderpur            LSTM   24 Thresholding        8,510     781     807,004
India   Silvassa               None        None              2,357     129     272,373
India   Sirpur                 None        None             47,702    1,069     95,185
India   Sivasagar              LSTM   12 Thresholding        3,425     666     343,765
India   Sonamura (II)          None        None              2,399      84      51,736
India   Sonbarsha              None        Thresholding        N.A     852    1,226,897
India   Sorada                 None        None              1,777     556     202,395
India   Srikakulam             None        Thresholding      9,500     577     405,924
India   Srinagar               None        None             11,332     149      59,301
India   Sripalpur              LSTM   24 None               11,975     627     431,731
India   Subhash Bridge         None        None             10,674    1,624   6,727,449
India   Surat(Seasonal)        None        None             64,336    1,207   3,542,243
India   Taibpur                None        Thresholding      1,681     759     712,146



                                      44

## Page 45

India        Terwad (Seasonal)     None                  Thresholding       2,520          198      295,149
India        Tezpur                LSTM             30 Manifold           385,072         2,958   1,229,469
India        THIMMANAHALLI         None                  None                 N.A         1,638     495,209
India        Thumpamon             None                  None                 891          664      848,504
India        Trimohinighat         LSTM             12 Thresholding         2,355          941      877,797
India        Triveni               None                  None              37,845          418      194,304
India        Tufanganj             LSTM             12 Thresholding         5,093          743      309,478
India        Turtipar              LSTM             36 Thresholding       123,551         3,000   2,749,257
India        Uskabazar             LSTM             12 Thresholding         2,432          737      621,876
India        Uttarkashi            None                  None               4,824         1,372     248,190
India        Vandiperiyar          None                  None                 802          491       59,600
India        Vapi                  None                  None               2,357           66       73,022
India        Varanasi              LSTM             42 Manifold           489,087         2,492   3,729,185
India        Wanakbori             None                  None              30,665         1,621     727,066
India        Warunjli              None                  None               1,891          968      281,286
India        Yennehole             None                  Thresholding         N.A          730      319,060
India        Yerli                 None                  None              16,517         2,476     714,312
India        Yingkiang (Km65)      None                  None             298,000         1,353      16,286
* Estimated drainage area: computed from HydroSHEDS (Lehner et al., 2008) based on gauge location,
i.e., for each gauge the closest watershed in the dataset is chosen. N.A. indicates points that were unable
to be associated to any watershed in the dataset.
** Population: The population was calculated by the intersection of AOIs with the population layer
“WorldPop Global Project Population Data” from Google Earth Engine, provided by
https://www.worldpop.org/.




                                                    45
