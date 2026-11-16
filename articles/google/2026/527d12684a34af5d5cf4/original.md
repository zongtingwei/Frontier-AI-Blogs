# Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search

Source: https://arxiv.org/pdf/2605.16238

## Page 1

2026-10-16



                                         Prospective multi-pathogen disease forecasting
                                         using autonomous LLM-guided tree search
                                         Sarah Martinson1,2 , Michael P. Brenner1,2 , Martyna Plomecka3 , Brian P. Williams1 , Nicholas G. Reich1,4,† and
                                         Zahra Shamsi1,†
                                         1 Google Research, 2 School of Engineering and Applied Sciences, Harvard University, 3 Google Deepmind, 4 University of

                                         Massachusetts Amherst



                                         Probabilistic forecasting of infectious diseases is crucial for public health monitoring and preparedness
                                         but has historically relied on labor-intensive manual model curation by expert modeling teams. Bespoke
                                         development is an obstacle to scaling models to granular geographic resolutions or emerging pathogens.




arXiv:2605.16238v2 [cs.AI] 14 Oct 2026
                                         Here, we present an autonomous system—Empirical Research Assistance (ERA)—using Large Language
                                         Model-guided tree search to iteratively generate, evaluate, and optimize executable forecasting software.
                                         Mostly, ERA was provided the kernel of methods to implement, and in a few instances it was given license
                                         to develop ideas from scratch. In a fully prospective, real-time evaluation during the 2025–26 United
                                         States respiratory season, ERA generated methodologically diverse models for influenza, COVID-19,
                                         and respiratory syncytial virus (RSV). Aggregating a selection of these automatically-generated models
                                         yielded an ensemble that ranked first overall in official Centers for Disease Control and Prevention (CDC)
                                         post-season evaluations and outperformed the gold-standard CDC forecast ensembles across all three
                                         pathogens in a real-time prediction challenge. Additionally, ERA successfully navigated data-scarce
                                         scenarios for RSV. Controlled retrospective ablations allowed for additional explorations of the impact of
                                         optimization target and instruction-following on forecast accuracy. Preliminary experiments indicate
                                         that ERA’s search optimization metric influences behavior of output forecasts, and using higher-tier
                                         language models in-search improves predictive performance. By autonomously generating interpretable
                                         code that creates epidemiologically relevant predictions, this framework provides a path toward rapidly
                                         scaling high-quality disease forecasting.


                                         Introduction
                                         Forecasting disease outbreaks is of critical importance for public health monitoring and response
                                         planning. In the past 15 years, the sophistication of probabilistic forecasting for epidemiology
                                         has increased dramatically in the United States (US). With some centralization of epidemiological
                                         forecasting efforts beginning prior to 2020 1–4 , the COVID-19 pandemic accelerated research and
                                         integration of forecasts into public health communication and decision-making 5–7 . Much of the
                                         innovation in these fields has been driven by collaborative modeling challenges run by governmental
                                         agencies or academic groups. These open challenges, many of which follow an emerging set of data
                                         standards for the field 8 , accept submissions from any research team, focus on transparency and
                                         careful evaluation, and typically integrate with public health decision-makers 6 . This allows different
                                         research groups with their own modeling expertise and opinions to contribute to a collective effort to
                                         improve disease forecasting.
                                             The United States Centers for Disease Control and Prevention (CDC) runs such collaborative
                                         forecasting hubs for major seasonal respiratory diseases, including influenza (FluSight 9 ), COVID-
                                         19 (COVIDHub 10 ), and, more recently, respiratory syncytial virus (RSV; RSVHub 11 ). Each week,
                                         updated surveillance data are released and participating teams submit standardized probabilistic
                                         forecasts for upcoming weeks. These hubs share a common operational structure and state-level
                                         public health surveillance data source, with weekly submissions and jurisdictional targets, with the

                                          † To whom correspondence should be addressed: shamsiz@google.com, nick@umass.edu

## Page 2

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



main outcome incident hospital admissions. Prior seasons have shown that models contributed by
academic, governmental and industry research teams routinely outperform simple reference models
such as seasonal average and persistence models, a result that has been shown consistently across
infectious disease forecasting challenges in the US, United Kingdom and France 7,12–16 .
    There is a wide diversity of different models submitted by individual teams: while some implement
explicit mechanistic models of disease transmission (e.g., compartmental state-space formulations
representing different stages of infection), others use methods from classical statistical frameworks
(e.g., auto-regressive or spatio-temporal regression models) or machine learning (ML; e.g., random
forests or neural networks). Additionally, many models hybridize these approaches, taking inspiration
from a mechanistic understanding of disease transmission without explicitly building a compartmental
model but rather implementing these concepts via statistical or ML techniques. Careful post-hoc eval-
uation has not shown consistent patterns of one kind of model outperforming others 12–14,17 . However,
probabilistic ensemble forecasts that combine these individual contributed models consistently rank
near the top of leaderboards 12,14,15,17–19 , and thus serve as state-of-the-art forecasts for public health
stakeholders.
    This paper examines whether Large Language Models (LLMs) in an agentic harness can create
epidemiological prediction models at the same level of skill as those created by teams in the forecast
hubs. If so, this could have widespread implications for epidemiological forecasting: the current
methodology is labor intensive, requiring many groups to build and maintain individual operational
models. Under the current system, expanding CDC-style hubs to different countries and infections is
labor intensive, with the main bottleneck being the lack of humans who can code appropriate and
accurate epidemiological models 6,8 . Automation could make it possible to do this at a larger scale
by allowing public health officials with epidemiological expertise but not expert-level programming
skills to orchestrate creation of a diverse array of models for a specific predictive challenge.
    We build on our previous work 20 , which showed that an LLM-based tree search algorithm called
Empirical Research Assistance (ERA) demonstrated competitive performance on COVID-19 forecasting
tasks compared to models written by experts when evaluated retrospectively. ERA uses an agentic
harness based on Monte Carlo Tree Search, inspired by AlphaGo 21 . By framing the creation of empir-
ical software as a ‘scorable task’ to optimize, the system iteratively generated, evaluated, and refined
Python code to minimize historical forecasting error. When seeded with high-level descriptions of es-
tablished epidemiological methods extracted from the literature, the search autonomously discovered
and hybridized modeling strategies, ultimately generating multiple models that performed on par with
or better than the official COVIDHub ensemble in retrospective analyses 20 . However, rigorous evalua-
tion in time-series forecasting settings such as this requires prospective, out-of-sample forecasting.
Retrospective studies inherently risk data leakage and hindsight bias regarding a pathogen’s overall
trajectory, and often fail to capture the chaotic realities of live forecasting, such as data reporting
delays, mid-season shifts in disease dynamics, holiday anomalies, and subsequent data revisions,
sometimes called ‘backfill’ 13,14,16,17 .
    For that reason, in this paper we report a fully prospective analysis of ERA-generated models
during the 2025-26 forecasting season across all three CDC Forecast Hubs—FluSight 9 , COVIDHub 10 ,
and RSVHub 11 . We executed ERA tree searches seeded with 90 unique candidate model prompts,
producing over 207,500 individual candidate models. From these, we selected 54 models (by validation
score and method diversity) and published them in the public GoogleHub∗ on the Google Research
GitHub repository. A subset of 19 models were further designated to serve as components of a Google
Research ensemble, yielding one forecast per pathogen, each submitted weekly in real time to the
relevant CDC hub with auditable time stamps (Supplementary Fig. 1). Human involvement in this
   ∗ github.com/google-research/google-research/tree/master/epi_forecasts




                                                                                                            2

## Page 3

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



process comprised setup and supervision of ERA runs (S.M., M.P., Z.S.), broader guidance on the use
of the system (M.P.B., B.P.W.), and epidemiological modeling expertise (N.G.R.).
    Additionally, we adapted this forecasting setup for two exploratory retrospective experiments: (1)
analyzing how the choice of search optimization metric influences forecast behavior, and (2) exploring
different configurations of ERA, including different Gemini tiers and an in-search ‘judge,’ which can
provide necessary guidance for the single-objective ERA search when strict methodological constraints
are desired.
    This paper demonstrates that ERA can generate, adapt, and replicate epidemiological forecasting
models across a range of methodologies that, when ensembled, outperform current state-of-the-
art methods and the gold-standard CDC hub ensembles—with the resulting Google-SAI ensemble
officially recognized by the CDC as the top-performing model of the 2025–26 season 22 . This automated
development strategy demonstrates the advantages of a wider and deeper iterative exploration of
modeling approaches and problem design than current standard practice of manual, bespoke model
development allows, while also highlighting the value of human expertise in guiding model selection
and development.


Results
We first outline our prospective results, showing model performance on each of the CDC’s forecasting
competitions during the 2025–26 forecasting season, as well as model performance of the individual
models submitted to GoogleHub. We then present results from two retrospective influenza forecasting
ablation experiments: (1) changing the optimization metric used for evaluation during ERA model
search; and (2) examining instruction-following capability of ERA under different configurations.


Prospective Model Performance

Task, evaluation, and model selection.

Each week, updated surveillance data on respiratory diseases in the US are released and participating
teams submit standardized probabilistic forecasts to the CDC’s FluSight 9 , COVIDHub 10 and RSVHub 11 .
The main target for each prediction challenge is incident hospital admissions across 53 jurisdictions
(50 states, Washington DC, Puerto Rico, and the entire US)† at horizons of zero to three weeks ahead,
with each forecast represented as a predictive distribution over 23 quantiles (Fig. 1a–c). Forecasts
are evaluated against observations that are released (and occasionally revised) in future weeks, and
are considered final after the end of the respiratory forecasting season. This setting is a leak-proof
prospective test, as no model can access the outcomes it is predicting, and all submissions carry a
publicly auditable time stamp on GitHub.
    We treated this forecasting task as an automated model discovery problem, deploying ERA to
generate, evaluate, and iteratively refine code for candidate forecasting models. Given a natural
language task specification, access to historical surveillance data, an evaluation harness with a defined
objective function, and a computational sandbox with access to relevant scientific libraries, ERA uses
an LLM-guided tree search to explore the space of possible modeling approaches autonomously (Fig. 2).
At each node of the search tree, the LLM reads and modifies the previous model code, the modified
model is executed and scored on a validation period, and the score is used to guide subsequent search
branching decisions. To guard against overfitting to the validation period, all candidate nodes are
   †While the CDC hubs accept optional submissions for the entire US, our pipeline generates and evaluates forecasts for

the 52 state and territory jurisdictions, excluding the national-level aggregate (see Methods for details).



                                                                                                                      3

## Page 4

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Figure 1 | Overview of the epidemiological forecasting task and evaluation framework. a Rolling
submission scheme. Historical surveillance data (black line) are available up to the forecast origin
(vertical dashed lines). At each weekly submission point, forecasts are generated for four subsequent
target weeks (horizontal arrows). b Depiction of a probabilistic forecast for one jurisdiction in a
submission week. Taking the end of the observed data as the origin, the model produces a full
predictive distribution via 23 quantiles for each of the four target horizons. The dotted line indicates
the median trajectory. c Task dimensions and scale for each pathogen: 52 US jurisdictions, 4-week
horizon, 23-quantile distributions, with weekly data updates and forecast submissions. d Sample
time series of weekly hospital admissions for influenza (top), COVID-19 (middle), and RSV (bottom)
for California, with non-overlapping temporal splits for validation (purple), retrospective testing
(orange), and prospective evaluation (green). A non-chronological ordering was used for influenza
forecast validation because the most recent season before the held-out set was deemed to be an
overly challenging test set due to it being a unusually high influenza season (see Methods).




                                                                                                          4

## Page 5

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



additionally evaluated on a separate retrospective test set (Fig. 1d, Supplementary Table 1), and final
models selected on the basis of combined performance across both periods (see Methods). Models
were deployed prospectively starting in November 2025; real-time forecasts were submitted to the
CDC hubs and pushed weekly to the GoogleHub repository for transparent evaluation over the season.




Figure 2 | The ERA System Architecture. The ERA workflow automates the translation of natural
language scientific model statements into optimized executable code. Inputs: ERA ingests a natural
language problem statement, datasets, and an evaluation harness. Processing: An LLM-driven tree
search explores a high-dimensional solution space, generating and refining Python implementations
of epidemiological models. Output: ERA returns the entire search tree, including Python code and a
corresponding evaluation score for each node. ERA identifies the best-scoring solution—a
mathematically optimized model that minimizes the defined loss function while adhering to
architectural constraints.

    Models were scored during search using the Weighted Interval Score (WIS; equation (1) in
Methods), a proper scoring rule well-matched to the 23-quantile submission format, and one that
approximates the Continuous Ranked Probability Score (CRPS), a well-known probabilistic evaluation
metric 23 . All leaderboard comparisons reported in this paper use WIS applied to log-transformed
targets and quantiles (referred to throughout as ‘log WIS’), a choice recommended for epidemiological
forecast evaluation 24 and consistent with the official CDC hub evaluation framework.
   To promote architectural diversity, we supplied ERA with a structured set of diverse prompts
containing instructions drawn from the metadata of other CDC-submitting models, relevant epidemi-
ological modeling literature, and suggestions from Gemini Deep Research (Methods).
    Around the beginning of the prospective submissions for each pathogen, we selected 34 influenza
models, 18 COVID-19 models, and two RSV models from the full pool of generated candidates on
the basis of retrospective validation and test performance (see Equation (3) and Supplementary
Section G for test and validation scores for all models), with an additional emphasis on maintaining
methodological diversity across the selected set. The significantly smaller RSV model pool reflects the
pathogen’s recent addition to forecast hubs and the limited number of available seasons of historical
target data. We submitted predictions from these models weekly with time stamps to GoogleHub.
From these, we selected a subset of models (seven for influenza, ten for COVID-19 and two for
RSV), for inclusion in the three Google-SAI submissions–the ensemble models submitted by Google
Research’s Science AI team to the CDC forecasting hubs. Ensembles are calculated by a direct quantile
average of component forecasts (Methods). Figure 3a shows example forecasts for California for each
of the three Google-SAI ensemble models.




                                                                                                          5

## Page 6

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




a Example Real-time Forecasts                    b Prospective Model Performance on CDC Forecasting
for California                                   Hubs for influenza, COVID-19 and RSV




Figure 3 | Prospective Performance of ERA-Generated Ensembles. a Weekly observed hospital
admissions (black) and Google-SAI ensemble forecast submissions for California, with median (dark
blue) 50%, and 90% prediction intervals (shaded regions), for influenza, COVID-19, and RSV.
See Supplementary Figs. 2, 6, 10 for forecasts for each jurisdiction. b Pairwise relative log WIS
ranking of the Google-SAI ensembles (dark blue) among eligible CDC hub submissions (lower is
better). For each pair of models ( 𝑖, 𝑗), the ratio of their mean log WIS scores is computed over tasks
both models submitted; the relative score for model 𝑖 is the geometric mean of these pairwise ratios
across all other models, rescaled so the CDC hub ensemble equals one (horizontal line; see Methods
for additional details). Values < 1 indicate better performance than the CDC ensemble. Models were
included in this comparison if they submitted scorable predictions for at least 80% of covered
reference dates (from 22 November 2025 for influenza, 13 December 2025 for COVID-19 and 3
January 2026 for RSV to 27 May 2026), horizons, and jurisdictions. The Google-SAI ensembles
achieved the best performance across all three pathogens, according to the pairwise relative log WIS
metric.




                                                                                                          6

## Page 7

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Ensembles of ERA-generated models perform competitively across pathogens.

Google-SAI ensembles achieved top-tier performance across all three pathogens for the 2025-26
forecasting season. Figure 3b shows the Google-SAI ensembles achieving the best pairwise relative log
WIS across all CDC hub-submitted models. Supplementary Tables 2, 4, 6 provide a complete summary
of performance of all models analyzed in this paper, including absolute and pairwise relative WIS
and log WIS, mean absolute error (MAE), and coverage of 95% prediction intervals; the Google-SAI
ensembles display competitive performance across all four metrics and has the best on pairwise relative
log-scale WIS, the official metric used to rank models by CDC 22 . We start our analysis period from the
first valid submission of the Google-SAI ensemble to each CDC hub (see Supplementary Sections 1, 2,
3). The task space for all analyses covers 52 jurisdictions (50 states, plus Washington DC and Puerto
Rico) and four horizons (Fig. 1c). For influenza, we evaluate models on a task space including 28
reference dates. Eligible models were those submitting predictions for ≥ 80% of tasks (≥ 4, 659 tasks).
Google_SAI-FluEns ranked first among 43 eligible submissions (out of 57 total models submitting
at least one prediction to FluSight) by pairwise relative season-average mean log WIS, with a score
of 0.91 vs. 1.0 for the official FluSight-ensemble, which is created by taking the median across all
eligible team submissions to the hub. Google_SAI-FluEnsalso ranks first in the CDC’s official FluSight
evaluation of the 2025-26 season 22 . For COVID-19, we consider 25 reference dates with the same
task space coverage as for influenza, resulting in a minimum required task space of 4, 160 tasks.
Google_SAI-Ensemble ranked first across 11 eligible COVIDHub submissions (out of 17 total), also
outperforming CovidHub-ensemble with a relative log WIS of 0.96. RSV models are evaluated over
23 reference dates, with the same eligibility criteria, i.e., models must have scorable predictions for
≥ 3, 660 tasks. Google_SAI-RSVEns ranked first among the four eligible RSVHub submissions (out of
nine total), outperforming RSVHub-ensemble with a relative log WIS of 0.89.
    Jurisdiction-level forecast plots for all three pathogens (Supplementary Figs. 2, 6, 10) illustrate
the behavior of these ensemble forecasts and of the ground truth observations across the analyzed
reference dates. Nearly all locations saw a clear ‘seasonal peak’ for influenza during the forecasting
period. For COVID and RSV, the magnitude of a seasonal rise and fall varied by location. For influenza,
the ensemble median roughly tracked the observed seasonal trajectory, although it tended to under-
predict as the season initially progressed and over-predict after the season peak. Predictive intervals
were wider during the rapid epidemic ascent in December 2025 and tightened through the peak and
decline phases from January 2026 onward. COVID-19 forecasts were generated over a more gradual
seasonal peak in most locations. RSV exhibited the most heterogeneous state-level dynamics, with
greater variation in the timing and shape of epidemic curves, and correspondingly wider predictive
intervals throughout the season. Overall, wider prediction intervals indicate greater uncertainty
about future epidemic trajectories, while narrower intervals indicate greater confidence in the range
of likely outcomes. Additionally, Supplementary Figs. 3, 7, and 11 show each of the Google-SAI
models achieving clearly better-than-average performance across all jurisdictions as compared to
other models submitting to the CDC hubs, with the exception only of Hawaii for COVID-19.
    This pattern of competitive consistency is preserved across all prediction horizons from zero to
three weeks ahead (Supplementary Tables 3, 5, and 7). For all three pathogens the Google-SAI
ensembles track within the top cluster of submitted models by log WIS at every horizon, well below
the CDC baselines, and maintain their relative positions without degradation at longer lead times.
    WIS is the sum of three components describing forecast behavior: dispersion (width of the predicted
distribution), overprediction, and underprediction 25 . We plot the decomposed season average WIS
for the top-performing eligible models submitting to each CDC forecasting hub in Supplementary
Figs. 4, 8, 12. Across pathogens, Google-SAI models exhibited a consistent asymmetry in their WIS
decomposition, with underprediction contributing more to mean WIS than overprediction. This


                                                                                                          7

## Page 8

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



asymmetry was relatively weak for COVID-19, more apparent for influenza, and strongest for RSV,
where underprediction accounted for nearly 60% of the total score. This trend of insufficient coverage
of unexpectedly high incidence appears across models for all three pathogens, potentially indicating a
fundamental challenge in the prediction of the onset and exponential growth of outbreaks.
    Standardized ranks provide an additional task-level view of relative performance, showing whether
a model is consistently competitive across forecasts or performs well on average despite occasional
poor rankings. For each task, a standardized rank of one indicates the best log WIS among submitting
models, while a rank of zero indicates the worst (see Methods for details). The standardized log
WIS rank distribution of FluSight-submitting models (Supplementary Fig. 5) shows substantial
variability in individual model performance. Among eligible models, excluding FluSight-ensemble,
Google_SAI-FluEns had the highest first quartile rank, meaning it ranked near the bottom less
often than any other individual model. Some models achieved high ranks more frequently, but also
had more frequent low-ranking forecasts. Consistent with previous findings 14 , FluSight-ensemble
had a narrower standardized rank distribution than most individual models, indicating that it was
rarely either the best or worst performer. This is expected for an ensemble that combines multiple
component models, as ensembles tend to be more robust across forecasting conditions rather than
dominant on every individual task. While Google_SAI-FluEns is also an ensemble, its component
models are fewer in number (seven versus 43), which limits the diversity-driven stabilization that
characterizes hub ensembles with many independent contributors. The standardized rank distributions
for the Google-SAI ensembles for COVID-19 (Supplementary Fig. 9) and RSV (Supplementary
Fig. 13) show similar patterns. Google_SAI-Ensemble ranked second among COVIDHub submissions,
and Google_SAI-RSVEns ranked first among RSVHub submissions with the smallest first quartile of
standardized ranks.

Discovery of diverse forecasting architectures.

All Google-SAI component models, along with additional candidate models, were submitted as in-
dividual forecasts to GoogleHub throughout the prospective season. These models were generated
using a structured set of prompts containing summarized method instructions from three broad
categories: (1) scientist-inspired methods adapted from existing literature and documentation on
human-developed models, (2) recombinations that combine pairs of distinct methodological frame-
works, and (3) AI-led methods, where an LLM suggests the modeling approach rather than following
a human-specified methodology (see Methods for additional detail). Figure 4 shows the relative log
WIS of every model in this repository against the respective CDC hub ensemble (values below one
indicate better-than-CDC-ensemble performance), alongside several top-performing independently
submitted models from each hub for context.
    Across all three hubs, Google-SAI ensemble forecasts achieved the best relative log WIS scores
across all internal component models and all top-performing hub-submitting models (Fig. 4). For
influenza, two ERA-generated component models from our prospective time-stamped repository
additionally outperformed FluSight-ensemble. Of these, one is an adaptation of an existing ‘scientist-
inspired’ method (G-Cornell_JHU-hierarchSIR), and the other a ‘recombination’, a hybrid of LANL-DBM
and LANL-Inferno. Both were included as components in Google_SAI-FluEns. For COVID-19, two
individual component models also outperformed CovidHub-ensemble: a scientist-inspired adaptation
(G-CADPH-CovidCAT_Ensemble) and a recombination (CMU_TimeSeries and UMASS_gbqr). Similarly,
for RSV, both individual AI-led models out-performed RSVHub-Ensemble.
    Pairwise comparisons between ERA-generated adaptations and their human-authored reference
models reveal that ERA-generated models can either ameliorate or degrade performance as compared
to their original scientist-created counterparts. No single prompting strategy reliably yields only good


                                                                                                          8

## Page 9

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Figure 4 | Individual ERA-generated Model Performance. The ERA pipeline generated a broad and
diverse pool of models during the prospective season. Each bar represents the season-average
pairwise relative log WIS of an individual model. For each pair of models ( 𝑖, 𝑗), the ratio of their
mean log WIS scores is computed over tasks both models submitted; the relative score for model 𝑖 is
then the geometric mean of these pairwise ratios across all other models, rescaled so the CDC hub
ensemble equals one (horizontal line). Values < 1 indicate better performance than the CDC
ensemble. CDC-submitted models are restricted to the top 20 best-performing eligible models
(≥ 80% task coverage), plus the CDC hub ensembles, baselines, and Google-SAI ensemble
submission (if they are not already selected). The ERA-generated component models (light blue) are
hatched by method origin: ‘scientist-inspired’ methods from hubs and relevant publications (solid
blue), method ‘recombinations’ (diagonal-hatched blue), and ‘AI-led’ methods (cross-hatched blue).
Additionally, CDC-submitted models (solid red) and CDC hub ensemble and baseline
(diagonal-hatched red) are included. Asterisks denote components of the Google-SAI ensemble
submission (dark blue). Note that relative log WIS scores may be different than in other figures (e.g.,
in Figure 3) because they are computed on different model sets. Top Influenza: 34 models generated,
with two individual ERA-generated models and Google_SAI-FluEns outperforming
FluSight-ensemble. Bottom left COVID-19: 17 models generated with
Google_SAI-Ensemble outperforming CovidHub-ensemble. Bottom right RSV: two novel models
generated, both outperforming RSVHub-ensemble in the hub’s inaugural season.




                                                                                                          9

## Page 10

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



models (Fig. 4). Prompts grounded in established domain literature (scientist-inspired) and those
‘recombining’ different paradigms can provide models that forecast competitively in mature contexts
such as influenza and COVID-19, but equally produce poorer-performing models. Methodological
diversity is a well-established driver of ensemble forecast skill 14 . Our results suggest this principle
extends to automated model generation: aggregating models across all three prompt strategies
yields ensemble predictions that consistently outperform both individual components and CDC hub
ensembles.
    However, the above comment on diversity applies to the methodologies requested in the scientist-
inspired prompts, rather than necessarily those implemented by the generated models. To assess
methodological fidelity, a subject-matter expert reviewed the 24 scientist-inspired ERA-generated
influenza models submitted to GoogleHub in the prospective study and classified each according to
how faithfully it implemented the requested methodology (Supplementary Table 2; see Methods). Of
the 24 models, 17 successfully followed the instructions, four implemented the requested methodology
only partially, and three failed to implement it. Partial or failed implementations were concentrated
among prompts specifying more complex mechanistic or statistical approaches, with omitted or
approximated components including Kalman filtering and explicit compartmental models, and some
models instead implementing simpler ML approaches such as gradient boosting. We investigate this
limitation further in a subsequent exploratory analysis. Importantly, the expert assessments for the
component models selected for Google_SAI-FluEns (Supplementary Table 2) confirm that, despite
occasional instruction-following failures, the final ensemble retains methodological diversity across
mechanistic, statistical, and machine learning paradigms.


Retrospective Experiments

Internal optimization metrics shape forecast behavior.

Beyond generating performant, production-ready models to predict outbreaks, the ERA pipeline
provides a systematic experimental mechanism to explore how problem framing impacts forecast
behavior. To explore the effects of ERA optimization metric on model output, we evaluated three
candidate metrics drawn from the two principal families of proper scoring rules for probabilistic
forecasting 26 . The first is CRPS, which measures the integrated squared difference between the
predictive cumulative distribution function (CDF) and the empirical CDF of the observation. The WIS
used in analyses in the previous section is a quantile-based approximation of CRPS 23 . The second
is the Logarithmic Score (Log Score), a classical proper scoring rule based on the log-probability
assigned to the observed outcome; to frame this as an optimization loss, we evaluate the negative
log-probability, where a lower score indicates better performance. The third is Log-scale CRPS, a
CRPS variant in which both predictions and observations are log-transformed prior to scoring (as for
log WIS), combining the distributional breadth of CRPS with greater sensitivity to relative errors
at low counts. See Methods (Equations (4)–(6)) for more detailed explanations of these scoring
functions.
    We used ERA to search for influenza models with the same data splits as described in Fig. 1, but
varied the optimization metric used for in-search evaluation. For each metric, we ran five independent
replicas of 2,500-node searches. Supplementary Figure 14 shows how the search evolved under each
metric by tracking the cumulative best score—the in-search validation score of the best model found so
far at each point in the search. These curves reveal differences across metrics in both search efficiency
and out-of-sample generalization. The continuous gradients provided by distance-based metrics
(CRPS and Log CRPS) allow the search to identify performant architectures rapidly, with cumulative
best test scores generally reaching their minimum between 500 and 750 nodes (Supplementary
Fig. 14, left and middle columns). However, searches under these metrics are also clearly susceptible

                                                                                                          10

## Page 11

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



to overfitting, visible in later stages of the search as rising test curves (orange) concurrent with falling
validation curves (purple). Because of this late-stage overfitting, the final validation-selected models
optimized for one metric do not always achieve the best test performance on that metric: notably,
optimizing for standard CRPS yields better late-search test performance on Log CRPS (panel d) than
optimizing for Log CRPS directly (panel e). Because WIS and log WIS approximate CRPS and Log
CRPS, respectively, this result partially explains our strong log WIS performance in the previous
section, even though those searches used WIS as the optimization metric. This late-stage overfitting
also reinforces the need to select best ERA nodes by selection score (see Methods, Equation (3)),
which includes components for both validation and test scores (with a larger weighting on test score),
rather than directly by validation score.
    We therefore selected a single best node from each replica using this score and evaluated its
test-period forecasts across all three metrics. Fig. 5 illustrates the resulting test-period forecasts from
the best node of one replica for each metric in three selected states‡ . Although all three models slightly
lag the true epidemic curve, underpredicting during the growth phase and overpredicting during the
decline, the size of these errors and the shape of the predictive distributions differ qualitatively by
metric. The CRPS-optimized model tracks the observed curve most closely—its medians come nearest
to the observed peaks, particularly in New York, though it briefly overshoots immediately after the
peak in California and Texas—and its prediction intervals contract tightly once admissions return to
low levels. In contrast, the Log CRPS- and Log Score-optimized models substantially underpredict
the peak in all three states. The Log Score-optimized model is further distinguished by intervals
that remain wider relative to observed admissions throughout the low-incidence end of the season
(March–June) in all three states, whereas CRPS intervals (and Log CRPS intervals in California and
New York) collapse onto the observations. These differences are consistent with how the metrics
weight errors: standard CRPS penalizes absolute errors and therefore rewards accurately capturing
the high-count surge, whereas Log CRPS penalizes multiplicative (relative) errors, so underpredicting
the peak by a given factor costs roughly the same as a comparable relative error at low counts. Finally,
the Log Score has a very harsh penalty (−∞) when a model assigns no probability to the eventual
outcome, so this incentivizes a wide spreading out of probability across a large range of possible
outcomes.
    Supplementary Table 8 summarizes test-period forecast quality and behavior across all replicas and
jurisdictions. Because post-search selection via Equation (3) avoids the late-stage overfitting seen in
Supplementary Fig. 14, the selected models for each optimization metric achieve, on average, the best
(lowest) test score on that metric. We additionally report mean bias (the average difference between
predicted median and observed admissions), the proportions of median under- and overprediction,
and the mean width of the 50% prediction interval. The two distance-based metrics (CRPS and
Log CRPS) yield similar aggregate bias and interval widths. Standard CRPS achieves the smallest
mean bias, most balanced under- and overprediction, and narrowest 50% prediction intervals (bolded
values). Models optimized for Log Score diverge most sharply, exhibiting the strongest underprediction
bias, widest prediction intervals, and highest variance across replicas. This is because Log Score
assigns an effectively infinite penalty when the observed value falls outside the predicted distribution,
which favors dispersed forecasts.
    Together, these results show that the choice of optimization metric in ERA measurably shapes
the behavior of final forecasts, and that ERA makes it practical to systematically experiment with
objective functions and problem design at scale. In our exploratory analysis, standard CRPS provided
the most stable search dynamics and the best-performing forecasts overall.
  ‡ The selected states are broadly representative of overall observed trends




                                                                                                            11

## Page 12

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Figure 5 | Forecast behavior differs by ERA optimization metric. Test-period forecasts of weekly
influenza hospital admissions in three selected states (rows: California, New York, and Texas).
Forecasts are from the best node (by selection score, Equation (3)) of the first of five replicas of ERA
searches optimized for CRPS (left), Log CRPS (middle), or Log Score (right). Black lines and points
show observed admissions. Each connected blue line is the median forecast issued on a single
reference date across its forecast horizons, and darker and lighter shading show the corresponding
50% and 95% prediction intervals (PIs); shading overlaps across consecutive forecasts.




                                                                                                          12

## Page 13

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Instruction-following fidelity varies across methods and search configurations.

In the prospective evaluation, most ERA-generated models implemented the requested methodology
successfully, but unsuccessful or partially successful implementations tended to substitute standard
ML regressors for more specialized statistical or mechanistic approaches. This limitation is important
because the strength of collaborative forecasting ensembles depends partly on methodological diversity
across mechanistic, time-series, statistical, and ML models 12,14 . Reproducing that diversity with
an automated system therefore requires not only instruction guidance but also a mechanism to
enforce method compliance. We therefore investigated how instruction-following fidelity varied with
the requested methodology and with underlying LLM, and whether fidelity could be improved by
evaluating methodological compliance during the search.
    We compared four ERA configurations: Gemini 2.5 Flash with an in-loop judge, and Gem-
ini 2.5 Flash, Gemini 3 Flash, and Gemini 3 Pro without a judge. We applied each configura-
tion to four established FluSight-submitting methods representing distinct modeling strategies:
UMass-gbqr 27 , UGA_flucast-INFLAenza 28 , Cornell_JHU-hierarchSIR 29 , and NU-PGF_FLUH 30 . Each
configuration–method combination was evaluated in three independent runs. An external post-hoc
judge, using method-specific rubrics calibrated against expert epidemiologist assessments, classified
each final implementation as a ‘Match’, ‘Partial Match’, or ‘No Match’. Predictive performance was
assessed using the selection score (3), with lower values indicating better forecasts (Methods).
    Instruction-following fidelity varied markedly across the requested methods (Supplementary
Table 9). While ten of 12 UMass-gbqr runs achieved a full match, none of the 12 NU-PGF_FLUH
runs did, indicating that fidelity depended strongly on the methodology being reproduced. Higher-
tier Gemini models yielded selected models with lower mean selection score for all four methods:
averaging the method-level means equally, selection score decreased from 255.7 with Gemini 2.5
Flash to 164.0 with Gemini 3 Flash and 143.4 with Gemini 3 Pro. Improvements in predictive
performance did not, however, consistently correspond to greater fidelity. For example, Gemini 3
Pro achieved full matches in all three Cornell_JHU-hierarchSIR runs but only partial matches in all
three UGA_flucast-INFLAenza runs. The effect of the in-loop judge was similarly method dependent.
Adding an in-loop judge to Gemini 2.5 Flash increased the total number of full matches from four
of 12 to seven of 12 and lowered mean selection score for three of the four methods. The clearest
improvement occurred for UGA_flucast-INFLAenza, for which full matches increased from one of
three runs to three of three and mean selection score decreased from 316.16 to 196.51. Conversely,
for Cornell_JHU-hierarchSIR, the ERA search with an in-loop judge produced one full match but
increased mean selection score from 179.09 to 411.97.
    Together, these results show that higher-tier LLMs consistently improved predictive performance,
whereas instruction fidelity and the benefits of in-loop judging varied across methodologies. Because
we evaluated only one implementation of the in-loop judge, these results do not establish whether
alternative judge designs or calibration strategies would produce more consistent improvements. Full
run-level results are reported in Supplementary Tables 10 for the in-loop judge and 11 for Gemini tier.


Discussion
This work demonstrates that an LLM-guided tree search system can generate epidemiological fore-
casting models that compete with the state of the art across three respiratory pathogens in a fully
prospective, leak-proof evaluation setting. The key finding is not that any single ERA-generated model
outperforms all alternatives, but rather that the system can rapidly produce a large, methodologically
diverse pool of competitive models whose ensemble matches or exceeds the gold-standard CDC
hub ensembles—themselves aggregations of forecasts from dozens of expert teams 12,14,18 . Crucially,

                                                                                                          13

## Page 14

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



every model in this pool is a complete, executable Python program whose forecasting logic and
timestamped outputs can be read, audited, and modified by any domain scientist. Model source code
and weekly forecast submissions are publicly available under the Apache 2.0 open-source license§ —a
property that distinguishes ERA from black-box AutoML 31 systems and aligns with the transparency
increasingly emphasized in public health forecasting.
    The practical implications of this automation extend beyond the specific pathogens studied here.
Currently, collaborative forecasting hubs rely on sustained, labor-intensive participation of expert
teams running and maintaining bespoke models week after week. This manual paradigm scales
poorly to highly granular geographic resolutions (e.g., US counties), new geographic regions, or
novel pathogens 1,8 . By automating model ideation, implementation, and evaluation, systems like
ERA can democratize access to expert-level forecasting, providing a concrete blueprint for deploying
ensemble-grade capacity at larger scales. Additionally, ERA could substantially lower the barrier to
entry for hub participation, enabling rapid deployment of competitive forecasting capacity in settings
that currently lack the specialized modeling workforce required. This potentially allows expanding the
forecast ‘hub’ concept 8 to jurisdictions and granularities where it is harder to attract expert attention.
    Notably, the RSV results presented here provide a direct test of a ‘cold start’ scenario. With
minimal historical data, no mature modeling literature to draw from, and a hub in its first season,
ERA’s best-performing models came from unconstrained architectural searches in which the system
discovered effective approaches without domain-specific guidance. While the resulting models were
necessarily simpler than those generated for influenza (both were gradient-boosted pipelines fed with
cross-pathogen auxiliary inputs), their top-ranked performance among the other RSVHub submissions,
ensemble and baseline models demonstrates that automated search can provide useful forecasting
capacity even in data-scarce regimes.
     One limitation of the ERA-generated forecasts presented and evaluated in this work is that, while
they achieve high accuracy scores relative to existing models, they suffer from similar systematic
biases observed in other models across multiple seasons of these forecasting efforts. Forecasts of
seasonal influenza and COVID-19 have struggled to capture dynamics of rapid increase and decrease
during seasonal epidemics: models tend to underestimate the rate of increase as the epidemic is rising
and the rate of decrease as it falls 14,17,19 . Forecasts generated by ERA are no exception. However, this
reflects not so much a limitation of the ERA model generation pipeline as it does a structural challenge
with developing a set of scorable tasks for epidemic forecasting that incentivize forecasts which
can be used for improving situational awareness during seasonal outbreaks or for decision-support.
Developing evaluation rubrics that are aligned with public health decision-making is an active area
of research 32–34 , and systems like ERA highlight possibilities for training models that have been
optimized for specific contexts. Indeed, our retrospective comparison of optimization metrics serves as
a first step in this direction. By demonstrating that the ERA search is responsive to the mathematical
properties of its reward signal, we highlight how forecasters can use this pipeline to rapidly discover
novel architectures tailored to specific settings or requirements.
    A second limitation concerns the ensemble aggregation strategy itself. In this study, the submitted
ensemble forecast was computed as a simple, equally weighted median across component models—an
approach that, while robust and well-established in forecasting practice 18 , makes no attempt to
learn from the relative strengths and weaknesses of its components. Yet the forecasting task is
inherently high-dimensional: individual models may excel in different jurisdictions, at different
forecast horizons, or under different epidemic conditions such as rapid growth versus post-peak
decline. The optimal combination strategy is therefore not a single set of static weights but a context-
dependent mapping—itself a challenging optimization problem 35,36 . Framing ensemble construction
  § https://github.com/google-research/google-research/tree/master/epi_forecasts




                                                                                                           14

## Page 15

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



as a scorable task and applying ERA’s tree search to find effective adaptive weighting schemes or
selection logic is a natural direction for future work.
    A further limitation of the prospective evaluation is that not all models are assessed on identical sets
of forecasting tasks. Models join hubs at different points in the season, occasionally skip submission
weeks, or cover different subsets of jurisdictions, meaning that each pairwise comparison is computed
over a different intersection of shared tasks. While the pairwise relative scoring framework we
adopt (following established practice 23 ) mitigates this by computing score ratios only over mutually
completed tasks and then averaging across all opponents, it does not fully eliminate the issue: a
model that begins submitting after a particularly difficult or easy phase of the epidemic is effectively
evaluated on a different forecasting problem than one that was active throughout. We partially address
this by imposing an 80% task-coverage eligibility threshold, but acknowledge that strict like-for-like
comparison across all models remains infeasible in any real-time collaborative forecasting setting.
The prospective evaluation is also restricted to subnational forecasts: we did not generate or submit
forecasts for the national US target accepted by the CDC Hubs, and all evaluations therefore concern
state- and territory-level jurisdictions.
    While traditional algorithms are expected to be deterministic from end to end, ERA automates
the exploratory model search process typically performed by human scientists, a process that is itself
inherently non-reproducible. Because ERA operates as a stochastic search algorithm subject to multiple
sources of randomness, independent searches seeded with the same prompt will naturally yield distinct
outputs. This variability is compounded by the rapid development cycle of foundation models; for
instance, the majority of the models composing the Google-SAI ensembles were generated using
Gemini 2.5 Flash, a model scheduled for deprecation in October 2026 37 . However, this stochasticity in
the discovery phase does not compromise the reproducibility of our results. The ERA-produced model
codes (and their corresponding forecasts) used in this study are entirely deterministic, auditable, and
reproducible. Rather than guaranteeing identical code generation across different search runs, ERA’s
contribution lies in discovering transparent, executable Python code that scientists can reliably run,
inspect, and maintain to reproduce the forecasts and analysis reported here.
    More broadly, the computational footprint of our prospective campaign—142 tree searches of
up to 2,500 nodes each—should be viewed as a snapshot of foundation model capabilities in the
Fall of 2025, when candidate code had to be frozen prior to the start of the forecasting season.
ERA’s extensive tree search over thousands of nodes was originally designed to compensate for the
higher coding and reasoning error rates of earlier-generation LLMs. As shown in our retrospective
comparisons across Gemini tiers, newer frontier models generate performant, compliant forecasting
code in substantially fewer attempts; consequently, research teams deploying agentic forecasting
pipelines today would likely require far smaller search budgets than the 2,500-node limit used here.
    The retrospective experiments presented in Results reveal the capabilities and structural limitations
of the current system. The bias toward gradient-boosted implementations—observed even when
the search was explicitly prompted with mechanistic or statistical instructions—likely reflects a
fundamental asymmetry in the training distribution across the Google Gemini model tiers tested in
this study: standard software patterns are more reliably generated than highly specialized scientific
frameworks. We showed that two complementary interventions can partially mitigate this bias: using
more capable foundation models (Gemini 3 Pro achieved full fidelity on some of the more complex
methods where Gemini Flash models could not), and deploying an LLM judge-in-the-loop to gate
non-compliant implementations. However, for the most specialized methods (e.g., NU-PGF_FLUH)
neither intervention was sufficient to achieve full methodological fidelity. We emphasize that these
instruction-following and in-loop judge experiments were designed as small-scale exploratory analyses
rather than an exhaustive benchmark, and could not be expanded further on the prospective baseline


                                                                                                           15

## Page 16

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



model due to the scheduled deprecation of Gemini 2.5 Flash
    Our results suggest that expert human judgment still plays a meaningful role in guiding model
development, even in a highly automated forecasting pipeline like ERA. The Google team that drove
this project included several scientists, analysts, and engineers (without explicit infectious disease
or epidemiological training) and one expert consultant from academia who has participated in
epidemiological forecasting challenges for over ten years. While the tree search experiments were
orchestrated, compiled and analyzed by the Google engineers, the expert provided input on ERA
prompt framing and which existing models to prioritize exploring, and gave judgments on how
faithful the ERA-generated re-implementations of models were. Additionally, the epidemiology expert
identified and suggested two models that were highly performant on FluSight Forecast Hub several
years ago but were no longer currently submitting: LANL-DBM and LANL-Inferno. ERA implemented a
recombination of these models, and this adaptation was one of the top-scoring models from GoogleHub
(Figure 4). Our Google-SAI ensembles were also generated using a direct average of human-selected
models from the ERA-generated pool. Although we could have automated model selection using
validation and retrospective test scores, this would not have considered model diversity. Therefore, we
suggest there is some anecdotal evidence that even in the presence of a highly automated LLM-driven
model-generation architecture, there remains a place for human expertise to highlight and drive
opportunities for model exploration.
    Our prospective results demonstrate that autonomous LLM-guided tree search can operate reliably
under the rigors of real-time public health surveillance, producing transparent, auditable forecasting
software that outperforms state-of-the-art human-curated ensembles across multiple pathogens.
Rather than replacing domain scientists with black-box predictions, systems like ERA shift the role
of human expertise from labor-intensive software implementation to high-level scientific direction,
including defining epidemiological hypotheses, curating data, and designing evaluation rubrics that
align with public health needs. By dramatically lowering the engineering barrier required to create
and maintain diverse model ensembles, autonomous code discovery offers a scalable blueprint for
rapid outbreak response across new pathogens, granular geographies, and resource-limited public
health settings.


Methods

1. Data and Forecasting Task

This study focuses on forecasting hospital admissions resulting from three major seasonal respiratory
pathogens in the US: influenza, COVID-19, and RSV. Unlike retrospective ‘hindcasting,’ this work
implemented a real-time prospective study, requiring models to generate predictions before the
ground-truth observations were recorded. This approach subjects the forecasting process to real-
time surveillance conditions, including reporting delays and data revisions typical of live national
healthcare systems.
   The scale of the forecasting task is high-dimensional, requiring full geographic coverage of the
US. Models provide predictions for 52 jurisdictions, including all 50 states, the District of Columbia,
and Puerto Rico. Although the CDC hubs also accept optional submissions for the national-level US
aggregate (a 53rd jurisdiction), we excluded the national target from our pipeline: national admission
counts are an order of magnitude larger than individual state counts (which can disproportionately
dominate training loss if pooled), and predictive quantiles cannot be directly summed across states
without explicitly modeling cross-jurisdiction covariance. Because the CDC evaluates state-level
performance separately from national-level forecasts using pairwise comparisons over shared tasks,
omitting the national aggregate does not incur any penalty in hub evaluations. For each jurisdiction,

                                                                                                          16

## Page 17

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



forecasts must cover the four time horizons required by the CDC Forecast Hubs, from zero to three
weeks ahead (Fig. 1c). Additionally, to characterize the uncertainty of future disease trajectories,
forecasts are produced in a probabilistic format rather than as single-point estimates. As illustrated in
Fig. 1b, for each target week, models generate a predictive distribution represented by 23 specific
quantiles (ranging from 0.01 to 0.99). This allows submissions to represent the full range of potential
outcomes, from the expected median trajectory to the low-probability tails of the distribution that
represent extreme surge events. Together, these requirements result in the generation of 4,784 unique
prediction points per infection type (calculated as 52 jurisdictions × 4 horizons × 23 quantiles) every
week.
    The primary data source for inputs and targets was the CDC’s Weekly Hospital Respiratory Data
(HRD) from the National Healthcare Safety Network (NHSN) 38 . As shown in Fig. 1a, the study follows
a rolling-origin submission scheme where new data are released weekly, encouraging a corresponding
weekly forecast submission. During our study period, this resulted in a total of 28 weekly submissions
for influenza, 25 for COVID-19, and 24 for RSV, of which 23 were included in the analysis (the first
submission was excluded due to an operational error in the submission pipeline).
    In our pipeline, preprocessing consisted of extracting jurisdiction-level weekly admission counts,
cleaning non-numeric entries, and linearly interpolating any missing weeks to produce a complete time
series grid across all 52 jurisdictions. The specific input features available to each pathogen’s ERA setup
differed based on data availability and relevance. Following the practice of other successful forecasting
models 27 , ERA-generated influenza models received weekly incident influenza hospitalizations and
were supplemented with a longer history of outpatient syndromic surveillance data from the CDC’s
ILINet system 39 (which predates the current target series by more than two decades, offering a longer
record of seasonal trends for influenza-like illnesses). COVID-19 models received weekly incident
COVID-19 hospitalizations. RSV models received weekly hospitalizations for all three pathogens
along with ILINet data to supplement the short history of the target (see Methods 5.1). Beyond this
standardized preprocessing, each generated model was free to implement its own additional feature
engineering within the ERA sandbox.
    The temporal data for each pathogen were divided into three non-overlapping splits to ensure
rigorous evaluation: Validation, Retrospective Test, and Prospective Held-out (Fig. 1d, Supplementary
Table 1). The Validation block was used during search for optimization; the Retrospective Test block
was used post-search for node selection (Methods 4.2); and the Prospective Held-out period represents
the live evaluation phase, where model performance was recorded in real-time against data that
did not exist during the development phase. For influenza, we chose to not use the most recent
season as the Retrospective Test season and instead use the 2022/2023 season. This was because
the 2024/2025 season was in many locations unusually high, and we thought that it might penalize
model formulations too harshly in the test phase.
   The above procedure was applied for the prospective and retrospective studies reported in Results.
While our prospective forecasts were generated in real-time using preliminary, less complete data
snapshots and evaluated using the finalized data, the retrospective analyses used the updated (revised
and back-filled) versions of the data. However, we note that this distinction is not a threat to the
study’s validity because retrospective models are compared solely against each other in internal
benchmarks rather than being measured against historical real-time hub submissions.


2. Evaluation Metrics

This study evaluates forecasts using variants of the Weighted Interval Score (WIS). WIS is a proper
scoring rule that penalizes both lack of precision (wide intervals) and poor calibration (ground truth


                                                                                                           17

## Page 18

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



falling outside the predicted quantiles). Small WIS values imply predictions are both sharp and
well-calibrated.
    Formally, let 𝐹 denote a predictive distribution of the quantity of interest 𝑌 with median 𝑚 and
central prediction intervals at levels 𝛼1 , . . . , 𝛼 𝐾 , where 𝑙𝛼𝑘 and 𝑢𝛼𝑘 are the 𝛼𝑘 /2 and 1 − 𝛼𝑘 /2 quantiles
of 𝐹 . The WIS for an observed value 𝑦 is defined as 23
                                                                      𝐾
                                                                                           !
                                          1                          ∑︁
                        WIS( 𝐹, 𝑦 ) =                𝑤0 | 𝑦 − 𝑚 | +      𝑤𝑘 · IS𝛼𝑘 ( 𝐹, 𝑦 ) ,                (1)
                                      𝐾 + 0.5
                                                                     𝑘=1

where 𝑤0 = 0.5, 𝑤𝑘 = 𝛼𝑘 /2, and the interval score for level 𝛼𝑘 is
                                                  2                                   2
                IS𝛼𝑘 ( 𝐹, 𝑦 ) = (𝑢𝛼𝑘 − 𝑙 𝛼𝑘 ) +        ( 𝑙 𝛼𝑘 − 𝑦 ) 𝟙( 𝑦 < 𝑙 𝛼𝑘 ) +        ( 𝑦 − 𝑢𝛼𝑘 ) 𝟙( 𝑦 > 𝑢𝛼𝑘 ) .   (2)
                                                  𝛼𝑘                                  𝛼𝑘
In this study, forecasts are represented by 23 quantiles corresponding to 𝐾 = 11 central prediction
intervals plus the median, yielding 𝛼𝑘 ∈ {0.02, 0.05, . . . , 0.80, 0.90}.
     The log WIS variant used for official CDC leaderboard rankings applies the same WIS formula (1)
to log-transformed predictions and observations, i.e., inputs are transformed following 𝑦˜ = log(1 + 𝑦 ),
where log is the natural logarithm and the offset of one accommodates possible zero counts. Concretely,
let 𝐹˜ denote the predictive distribution of log(1 + 𝑌 ) induced by 𝐹 , or, equivalently, the distribution
with quantiles log(1 + 𝑙 𝛼𝑘 ) , log(1 + 𝑢𝛼𝑘 ), and median log(1 + 𝑚). Then, log WIS = WIS( 𝐹˜, 𝑦˜).
    Because not all models submit predictions for the same set of tasks—some join later in the season,
omit certain reference dates, or cover fewer jurisdictions or prediction horizons—direct comparison of
mean absolute scores can be misleading. We therefore report pairwise relative WIS 14 as the primary
model comparison metric in aggregated settings. For each pair of models ( 𝑖, 𝑗), the ratio of their
mean scores is computed over the intersection of tasks both models submitted; the relative score for
model 𝑖 is then the geometric mean of these pairwise ratios across all opponents 𝑗 ≠ 𝑖. We rescale
scores so the relevant CDC hub ensemble reports a score of one, and scores below this indicate
better-than-ensemble performance. We compute this metric for WIS and log WIS, and report both
in Supplementary Tables 2, 4, and 6. Pairwise relative log WIS serves as the primary ranking metric
throughout the prospective comparisons in this work, as it does in official CDC comparisons 22 .
      As seen in Equation (2), the interval score strictly partitions into three distinct penalty components:
dispersion ( 𝑢𝛼𝑘 − 𝑙 𝛼𝑘 ), which measures the inherent width or uncertainty of the forecast; overprediction
 2
   ( 𝑙 − 𝑦 ) 1( 𝑦 < 𝑙𝛼𝑘 ), which penalizes the model when the true observation falls below the predicted
𝛼𝑘 𝛼𝑘
interval; and underprediction 𝛼2𝑘 ( 𝑦 − 𝑢𝛼𝑘 ) 1( 𝑦 > 𝑢𝛼𝑘 ), which applies when the observation falls
above it. By summing these components separately across all 𝐾 intervals via Equation (1), we can
distinguish models that are uninformative because of excessive hedging (dominated by dispersion)
from those suffering from severe directional biases (dominated by over- or underprediction) that a
single aggregate score would obscure. We plot WIS decomposition in Supplementary Figs. 4, 8, 12.
    Additionally, to complement these aggregate scores with a measure of consistency, we report
standardized ranks 14 . For each individual forecasting task (a unique combination of jurisdiction,
horizon, and reference date), all submitting models are ranked by log WIS and the ranks linearly
rescaled to [0, 1], where 1 denotes the best-performing model on that task and 0 the worst. The
resulting distribution of standardized ranks across tasks summarizes how frequently a model performs
near the top or bottom of the model set, capturing variability in performance that aggregate mean
scores alone would obscure.
   An additional qualitative evaluation assessed whether the ERA-generated code followed the
methodological instructions provided in each prompt (Supplementary Table 2). One coauthor (N.G.R.)

                                                                                                                         18

## Page 19

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



reviewed the instruction text and corresponding output code and classified each model as ‘Success’,
‘Partial fail’, or ‘Fail’. Models classified as Success’ followed all instructions that were feasible within
the connected sandbox, excluding requests to access unavailable data or libraries. ‘Partial fail’
indicated that most major components were implemented but one or more substantive methodological
requirements were omitted or approximated (for example, omitting a requested Kalman filter or
implementing an approximation rather than an explicit compartmental model). ‘Fail’ indicated that
the requested methodology was largely or entirely disregarded (for example, implementing gradient
boosting when an SIR-type model was requested).

3. The ERA Framework

Empirical Research Assistance (ERA) is an autonomous system that automates development of
empirical software for scorable scientific tasks 20 . It searches over the space of code implementations
using a tree search algorithm: each node in the tree corresponds to a concrete implementation of the
required task, including specific combinations of feature engineering, data preprocessing, and model
architecture, and is scored against a predefined objective function. Node selection for tree expansion
balances exploitation of the highest-scoring candidates with exploration of less-visited ones via a
Predictor + Upper Confidence bound applied to Trees (PUCT) algorithm.
    The search is guided by an LLM—specifically, by one of the Gemini family of models—acting as
an agent that generates, tests, and refines Python code. Starting from a natural language problem
statement, the agent proposes initial architectures and iteratively improves them based on execution
feedback and performance scores (Fig. 2). This branching structure allows the system to explore
multiple modeling paradigms simultaneously (executing on ten parallel threads), learning from the
successes and failures of previous nodes to discover increasingly effective solutions. To manage
computational resources and ensure system stability, ERA search trajectories are bounded by dual
constraints: a maximum number of explored nodes and a cumulative execution time limit within the
sandbox environment.
    To maintain scientific rigor and prevent data leakage, ERA operates within a secure, immutable
evaluation harness. This harness contains relevant ground truth datasets and evaluation logic but is
entirely hidden from the LLM agent. The agent can submit code to the harness and receive performance
metrics and error logs, but it cannot modify the evaluation protocol or access ground-truth data from
the held-out periods. This ‘blind’ evaluation ensures discovered models are robust and prevents the
system from ‘hacking’ evaluation criteria.

4. ERA Configuration for Epidemiological Forecasting

This section describes two task-specific design choices made to apply ERA to multi-pathogen forecast-
ing: a structured prompting strategy across multiple search modes, and a two-stage model selection
scheme that separates search-time scoring from post-search node selection. Both are part of the
pipeline used to generate models for prospective submission to the CDC hubs.

4.1. Method Prompt Sources

Each independent ERA search used for this analysis ran for up to 2, 500 generated nodes or until
a cumulative sandbox execution time limit of 2500 hours over ten parallel threads was reached,
whichever came first. Because candidate evaluations within each search tree were executed across
ten parallel sandbox threads, the 2,500-hour cumulative compute cap corresponded to a maximum
wall-clock runtime of approximately 10.4 days per search (which only a few compute-intensive
searches reached; most terminated earlier upon reaching 2,500 nodes). Total computational cost per

                                                                                                           19

## Page 20

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



ERA search depends on LLM token usage (which scales with prompt length, generated code length,
and model tier) and sandbox CPU execution time. Because the prospective searches used Gemini 2.5
Flash on CPU sandboxes with a prompt scaffold similar to our prior study 20 , per-node LLM token
usage was comparable to the values reported there (approximately 10,000 request tokens and 3,000
response tokens per node).
   Within these total node and time bounds, the LLM agent generated candidate code that was
executed inside a sealed evaluation harness described in the previous section; only the resulting score
and execution logs were returned to the agent, with all data and evaluation logic immutable from the
agent’s perspective.
    For each pathogen and forecast origin, searches were initialized under one of three prompt regimes.
‘Scientist-inspired’ prompts provide the agent with a description of an existing methodology—drawn
from metadata of models submitting to one of the forecasting hubs (e.g., FluSight) or summarized from
a published paper—and instruct it to implement and refine that method. ‘Recombination’ prompts
provide descriptions of two distinct existing methods and instruct the agent to combine their logic
into a single hybrid model that encompasses the strengths of both components 20 . ‘AI-led’ searches
receive either a method prompt generated by Gemini Deep Research or only the task description,
leaving the search unconstrained over architectures.
    Influenza benefited from the richest existing modeling ecosystem resulting in 56 unique prompts
and modeling strategies: its prompt set spanned active FluSight and COVIDHub submissions, his-
torically high-performing methods identified by experts from the published literature, modeling
suggestions generated by Gemini Deep Research, and a structured grid of mechanistic–statistical
recombinations. For COVID-19, ERA prompts primarily targeted active COVIDHub submissions,
supplemented by a subset of high-performing models carried over from the prior retrospective study 20 .
This was the inaugural season of RSVHub, an infection that is less modeled in published literature.
We used 14 prompts targeting the small number of available RSVHub methods alongside Gemini
Deep Research-suggested architectures; the limited pool of viable base models precluded systematic
recombination.
    The canonical base prompt used as a scaffold to seed all influenza ERA runs is included in
Supplementary Section 1, with infection-specific variants for COVID-19 and RSV in Supplementary
Section 2. Additional specific modeling instructions provided to ERA for each method can be found in
the GoogleHub repository¶ .

4.2. Two-stage Model Selection

Optimization metric and moving-window aggregation. During search, candidates were scored
using WIS on the validation block of the relevant pathogen-season split (Fig. 1d, purple). To avoid
rewarding candidates that fit narrowly to a single forecast origin, each candidate’s validation WIS
was aggregated across multiple rolling origins within the validation block. This encourages the search
to select models that perform consistently across epidemic phases in a season (growth, peak, and
decline). This aggregated validation WIS drove node selection within the PUCT tree search.
Post-search node selection. A single ERA search produces a tree of candidates whose aggregated
validation WIS scores are known by construction. To choose one representative model per search
while protecting against overfitting to the validation block, we evaluated every node post-hoc on
a held-out retrospective test block (Fig. 1d, orange)—a period never seen by the agent during the
  ¶ https://github.com/google-research/google-research/tree/master/epi_forecasts




                                                                                                          20

## Page 21

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



search—and selected the node minimizing

                   Selection Score = Validation WIS + 2 × Retrospective Test WIS.                         (3)

The 2× weighting on the retrospective test term places greater emphasis on out-of-search generalization
than on in-search fit.

5. Real-time Prospective Implementation

5.1. Pathogen-specific Implementations

The application of ERA varied across the three target pathogens due to differences in data availability
and hub maturity. Influenza benefited from a mature forecasting ecosystem, allowing for a large pool
of candidate models (see Methods 4.1). For COVID-19, in addition to new ERA-generated models, five
models were carried over from a retrospective study 20 and fine-tuned on the larger validation dataset
available for this prospective season. RSV presented a qualitatively different challenge. Historical
surveillance data for this pathogen are extremely limited, the published forecasting literature is
sparse, and the short available hospitalization record constrained the size of meaningful validation
and test splits. To compensate, we provided ERA models with concurrent COVID-19 and influenza
hospitalization time series as auxiliary inputs to harness for generalizable cross-pathogen patterns.
This resulted in a comparatively smaller pool of models (see Supplementary Fig. 1).

5.2. Model Selection

Initially, to construct a large library of reasonable forecasting candidates, we executed a wide array of
independent ERA search experiments prior to the start of the prospective season using the prompt
sources outlined in Methods 4.1. Then, the optimal ‘best node’ from each independent search tree
was identified using the compound selection score (3). From this pool, a subset was curated for
inclusion in GoogleHub based on a combination of their performance scores and methodological
diversity. Finally, a smaller, high-performance subset was selected to form the official Google-SAI
submission ensemble for each pathogen. The model selection process is outlined in Supplementary
Fig. 1.
    For several modeling strategies, multiple independent ERA search runs were conducted. When
an initial run failed to reproduce the target methodology faithfully—as assessed by expert review—
additional runs were launched with modified configurations to increase the likelihood of a faithful
implementation. In some cases, a non-faithful adaptation nonetheless produced strong forecasting
performance and was retained in the model pool alongside its more faithful counterparts. This
accounts for the presence of multiple versions of certain models in GoogleHub and in Supplementary
Tables 2, 4, 6 (indicated by version 𝑣).
    We note that, for influenza, a strategy shift occurred around January 24, 2026; upon learning that
the CDC utilizes log WIS rather than WIS as the primary metric for official evaluations, we updated
our selection process to prioritize models based on Log WIS performance. We did not rerun ERA to
search for models, rather, we calculated log WIS scores post-hoc and used these to select best models
for inclusion in GoogleHub and in Google_SAI-FluEns. We examine the sensitivity of downstream
forecast behavior to this choice of optimization metric in Results.

5.3. Generating Prospective Forecasts and Ensembles

The prospective evaluation phase consisted of approximately 25 weeks of live submissions to the
three forecasting hubs. Selected models (described in the previous section) were frozen at the season

                                                                                                           21

## Page 22

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



start—ERA was run once to generate each model, then the same model code was retrained each
week using the real-time surveillance data released that week. Retraining models consisted solely of
refitting their statistical parameters (e.g., autoregressive coefficients, regression weights) and tuning
internal hyperparameters (e.g., lag lengths, window sizes) via rolling validation loops executed in
the training and validation windows. Models then generated forecasts for each week’s reference
date, including predictions for all four horizons and all 52 jurisdictions, which were submitted to
GoogleHub weekly.
    Final ensemble forecasts for all three pathogens were generated using a median ensemble approach,
where the prediction for each jurisdiction and horizon was calculated as a direct quantile average of
the 23 quantiles across all participating component models, still ensuring monotonicity of the outputs.


6. Retrospective Experiment Design

6.1. Analysis of Optimization Metrics

We investigated how the choice of ERA’s internal optimization metric dictates stability of the search
and the behavior of output forecasts. For each optimization metric, we conducted five independent
ERA searches, yielding 15 searches in total. All searches used the same influenza forecasting task,
prompt, data, and computational budget, such that only the optimization metric differed between
conditions. During search, candidate nodes were scored on the validation set using the assigned
optimization metric. Following search completion, all nodes from each search tree were evaluated
post-hoc on the retrospective test set using the same metric, and one final node per search was
selected using Equation (3), with the validation and retrospective test WIS terms replaced by the
corresponding optimization metric. The resulting five selected models for each condition were then
evaluated using all three metrics, allowing us to assess both performance on the metric targeted
during search and performance under the alternative scoring rules.
    We run ERA using three additional optimization metrics from the two principal families of proper
scoring rules for probabilistic forecasting 26 . First, the Continuous Ranked Probability Score (CRPS)
is a distance-based metric that measures the integrated squared difference between the cumulative
distribution function (CDF) of the forecast 𝐹 , and the empirical CDF of the observation 𝑦 . It is defined
as                                              ∫ ∞
                                CRPS( 𝐹, 𝑦 ) =       ( 𝐹 ( 𝑥 ) − 𝟙( 𝑥 ≥ 𝑦 )) 2 𝑑𝑥,                     (4)
                                                     −∞
where 𝟙( 𝑥 ≥ 𝑦 ) is an indicator function that equals one if 𝑥 ≥ 𝑦 and zero otherwise. CRPS penalizes
both over- and underprediction continuously, scaling with the absolute magnitude of the forecast
error. The WIS (1) serves as a discrete approximation of this exact CRPS integral, evaluating the
predictive distribution across a finite set of quantiles.
    Second, Log-scale CRPS adapts this distance metric for epidemiological targets that span multiple
orders of magnitude, applying greater sensitivity to relative rather than absolute errors. It is computed
by applying a natural logarithm transformation to both the predictive distribution and the ground
truth observation prior to scoring
                                              ∫ ∞
                       Log-CRPS( 𝐹log , 𝑦 ) =     ( 𝐹log ( 𝑥 ) − 𝟙( 𝑥 ≥ log( 𝑦 ))) 2 𝑑𝑥,              (5)
                                                     −∞

where 𝐹log represents the CDF of the log-transformed predictions. In practice, to accommodate
zero-counts in incidence data, a +1 offset is added to both predictions and observations prior to
transformation. This is the continuous analogue of log WIS.



                                                                                                          22

## Page 23

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



    The Logarithmic Score (Log Score) is a local proper scoring rule based on the predictive probability
density or mass function, 𝑓 . Because the ERA evaluation harness requires a metric to be minimized
(a loss function), we evaluate the negative log-probability assigned to the true observation 𝑦

                                        Log Score( 𝑓 , 𝑦 ) = − log( 𝑓 ( 𝑦 )) .                            (6)

Unlike distance-based metrics, the Log Score evaluates only the probability mass placed exactly on
the observed outcome. Consequently, if a model’s predictive distribution assigns zero probability to
the ground truth outcomes, it incurs an effectively infinite penalty (as − log(0) → ∞), regardless of
how close the bulk of the distribution falls to the observed value.
    To enable the calculation of Log Scores during these optimization experiments, we modified the
predictive output format. Rather than generating the standard 23 quantiles, models in this subset
were required to output 1,000 predictive samples per target. This sample-based format allowed for
the use of the scoringrules 40 library, which provides robust implementations for Log Score, CRPS,
and Log-CRPS calculations. To guarantee data integrity, all retrospective experiments were conducted
using an immutable evaluation harness that isolated the LLM agent from the ground-truth data
(Methods 3).

6.2. Evaluation of ERA Instruction Following

We conducted a retrospective sensitivity analysis to assess how instruction-following fidelity varied
with the LLM used for code generation and with the inclusion of an in-loop fidelity judge. We
compared four search configurations: (1) Gemini 2.5 Flash without an in-loop judge, (2) Gemini 2.5
Flash with an in-loop judge, (3) Gemini 3 Flash without a judge, and (4) Gemini 3 Pro without a
judge. The in-loop judge (itself a call to Gemini 2.5 Flash) was evaluated only with Gemini 2.5 Flash
and was not crossed with the two Gemini 3 configurations.
    We applied each configuration to four established FluSight methods spanning distinct modeling
strategies: (1) a pure ML gradient-boosting model UMass-gbqr 27 , which uses feature engineering and
gradient boosting; (2) a package-dependent spatial time-series model UGA_flucast-INFLAenza 28 ; (3)
a hierarchical compartmental model Cornell_JHU-hierarchSIR 29 ; and (4) a probability-generating-
function-based model NU-PGF_FLUH 30 . Each method was used as the target for each of the four ERA
configurations described above. Three independent search trajectories were conducted for each
configuration–method combination under matched computational budgets, giving 48 searches in
total.
   All searches were subject to the same stopping criteria. A search terminated after either 2,500
explored nodes or 2,500 cumulative hours of parallel sandbox runtime, whichever occurred first.
These dual criteria bounded both the breadth of the search and the computational time available to
models with different runtime requirements. Within each trajectory, the final model was selected
according to the selection score defined in Equation (3).
    For the configuration incorporating an in-loop judge, Gemini 2.5 Flash was used both to generate
code and, through a separate and independent API call, to assess fidelity. After code had been
generated at each node, the judge received the method-specific seed instruction together with the
candidate model code (Supplementary Section D). It then assigned an instruction-fidelity score from
one to ten. Candidate implementations meeting the prespecified threshold of seven proceeded to full
validation and received a validation-based score. Candidates below the threshold were not validated
and were instead assigned a penalty value of 1,000 when calculating the in-search validation WIS.
The judge therefore acted as a binary gate within the otherwise single-objective search, preventing
candidates assessed as non-compliant from advancing on the basis of predictive performance alone.


                                                                                                           23

## Page 24

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



    After search completion, the selected model from every trajectory was evaluated by the same
external post-search judge. Unlike the generic in-loop judge, the external judge used a method-
specific rubric developed by an expert epidemiologist (N.G.R.). Each rubric identified the principal
features required for the generated code to constitute a faithful implementation of the corresponding
reference method. On the basis of the generated code and this rubric, the external judge classified
each implementation as a ‘Match,’ ‘Partial Match,’ or ‘No Match.’ This post-search assessment did
not affect model selection and was used only to evaluate the methodological fidelity of the selected
models.
    We assessed concordance between the external judge and independent classifications made by
N.G.R. on a subset of ten retrospectively generated models. The classifications agreed in all but one
case. In the discordant case, the generated code nominally implemented the requested method in a try
block but fell back to degenerate output via an except clause, which the judge assessed as compliant
based on the code structure alone. This case identified a limitation of code-only fidelity assessment
when the implemented fallback behavior differs from the apparent primary implementation.


Data Availability
All surveillance data used in this study are publicly available. Hospital admission data were obtained
from the CDC’s National Healthcare Safety Network (NHSN) Weekly Hospital Respiratory Data
reporting system 38 . Outpatient syndromic surveillance data were obtained from the CDC’s ILINet
system 39 . Forecast submissions from all participating teams are publicly available through the CDC
FluSight 9 , COVIDHub 10 , and RSVHub 11 repositories.


Code Availability
ERA-generated model source codes for models that were submitted prospectively and their weekly
submissions are publicly available at the Google Research GitHub repository, GoogleHub: https://
github.com/google-research/google-research/tree/master/epi_forecasts. The same repository
also contains prompts used to seed relevant ERA runs. The prospective analysis in this paper pulled
forecasts from this repository, as well as from FluSight, COVIDHub and RSVHub. Analysis code
is publicly available at https://github.com/sarahmart/epi-hub-analysis. This work follows all
EPIFORGE 2020 41 recommended reporting items for epidemic forecasting and prediction research.




                                                                                                          24

## Page 25

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



A. Prospective Model Generation




Supplementary Figure 1 | Flowchart showing the model selection process for the prospective study,
from candidate prompt construction for ERA through internal hub model selection and final
ensemble inclusion and submission for influenza, COVID and RSV.


Supplementary Table 1 | Validation and test periods for each pathogen. The validation period was
used during ERA model search to calculate an evaluation score for selecting nodes in the tree for
further exploration. The retrospective test period was entirely unseen during search and was used to
calculate scores for best-node selection (see Equation (3)). Validation and test periods for all three
pathogens are illustrated in Fig. 1.

               Pathogen       Validation Period                        Retrospective Test Period
               Influenza      2023-10-13 to 2024-05-15 &               2022-10-15 to 2023-05-15
                              2024-10-15 to 2025-05-15
               COVID-19       2023-06-01 to 2024-06-01                 2024-06-01 to 2025-09-01
               RSV            2024-10-01 to 2025-07-01                 2025-07-07 to 2025-11-07


B. Prospective Model Performance Analysis
This section contains additional analysis figures and tables for the models submitting prospectively to
the three CDC hubs and for component models submitted to GoogleHub. All analyses are restricted to
52 jurisdictions (50 states, Washington D.C., and Puerto Rico; national-level forecasts are excluded)
and to forecast horizons 0–3 weeks ahead (horizon -1 excluded).


1. Influenza

Here, we present individual analysis for influenza forecasts, both for our component models and
for those models submitting to the FluSight Forecast Hub. Models submitting influenza forecasts
are analyzed over reference dates from 22 November 2025 to 27 May 2026 (28 reference dates,
covering a total of 5, 824 forecasting tasks). Analyses are restricted to models submitting for ≥ 80%
of the required task space, i.e. ≥ 4, 659 tasks (unless otherwise specified). Under this criterion, 43
hub-submitting models are eligible for analysis out of a total of 57 models which submitted at least
one task prediction to the FluSight Forecast Hub this season.




                                                                                                          25

## Page 26

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Supplementary Table 2 | Summary performance of ERA-generated component models and the top-
ranked eligible models submitting to FluSight Forecast Hub. Model names prefixed by * are included
in Google_SAI-FluEns; the Type column labels each ERA model as Scientist-inspired, Recombination,
or AI-led, while hub models are marked CDC. Columns report, per model: the number of scored
tasks; pairwise relative log WIS and WIS (relative to the FluSight ensemble = 1); mean log WIS and
mean WIS; mean absolute error of the median forecast (MAE); and empirical coverage of the 95%
prediction interval (95% Cov.). The absolute-error columns (Mean log WIS, Mean WIS, MAE) are
shaded independently from green (lowest, best) to red (highest, worst) across models; the pairwise
relative columns use a diverging scale centered at one, where values below one (green) indicate
better and above one (red) worse performance than the ensemble; 95% coverage is left unshaded,
as its target is ≈95% rather than a minimum or maximum. Models are ranked by pairwise relative
log WIS (ascending). For each pair of models, pairwise relative score ratios are calculated over the
intersection of tasks both models submitted, then geometrically averaged across all opponents, so
the metric is not affected by differences in the set of tasks each model chose to forecast 23 . Because
pairwise relative WIS is computed on the task overlap between each pair of models, which varies
across pairs, a model can have a lower mean log WIS than another yet a higher pairwise relative log
WIS. The Replica judgment column gives an expert assessment of whether each ‘scientist-inspired’ ERA
replica’s code followed the model’s stated methodology: ✓ Success, #  G Partial fail, ✗ Fail.

                                          Rel.     Mean                                                            Replica
                                  n                           Rel.     Mean                 95%
 Model                                    log       log                           MAE                       Type    judg-
                                tasks                         WIS      WIS                  Cov.
                                          WIS      WIS                                                              ment
 Google_SAI-FluEns              5824      0.93     0.297      0.94      58.6      89.9      94%             CDC
 UGA_flucast-INFLAenza          5408      0.95     0.308      0.92      51.2      75.6      90%             CDC
 FluSight-HJudge_
                                5824      0.96     0.309      0.95      60.2      91.6      91%             CDC
 ensemble
 CMU-TimeSeries                 5616      0.96     0.306      0.88      57.7      89.0      94%             CDC
 FluSight-trained_mean          5824      0.97     0.311      0.97      61.0      91.7      90%             CDC
 *G-Cornell_JHU-                                                                                      Scientist-
                                5616      0.98     0.304      0.93      56.8      75.4      70%                      ✗
 hierarchSIR                                                                                          inspired
 *G-LANL_DBM x LANL_
                                5824      0.98     0.307      0.81      48.3      74.4      97%      Recombination
 Inferno
 UMass-flusion                  5616      0.99     0.314      0.96      57.8      84.3      83%             CDC
 OHT_JHU-nbxd                   5824      0.99     0.306      1.06      65.0      98.4      84%             CDC
 FluSight-trained_med           5824      1.00     0.322      0.97      61.0      93.3      92%             CDC
 NAU-vulPES                     5824      1.00     0.322      0.95      59.2      92.6      93%             CDC
                                                                                                        CDC
 FluSight-ensemble              5824      1.00     0.326      1.00      64.0      95.5      90%
                                                                                                      ensemble
                                                                                                      Scientist-
 G-UMass-gbqr                   5824      1.01     0.323      1.00      62.8      93.5      84%                      ✓
                                                                                                      inspired
 UVAFluX-FS_OptimWISE           4992      1.01     0.297      1.07      58.3      85.1      87%             CDC
 G-LANL_DBM v2                  3952      1.02     0.282      1.29      30.8      46.7      93%         AI-led
                                                                                                      Scientist-
 G-PSI-PROF_MOA                 5200      1.02     0.304      0.99      57.8      83.6      84%                      ✗
                                                                                                      inspired
 *G-LANL_DBM x UMass_
                                5200      1.03     0.306      1.01      58.2      88.5      97%      Recombination
 Flusion



                                                                                                                         26

## Page 27

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                         Rel.     Mean                                                            Replica
                                 n                           Rel.     Mean                 95%
Model                                    log       log                           MAE                       Type    judg-
                               tasks                         WIS      WIS                  Cov.
                                         WIS      WIS                                                              ment
FluSight-lop_norm              5824      1.03     0.333      0.98      61.7      96.1      98%             CDC
                                                                                                     Scientist-
*G-NU-PGF_FLUH v3              3952      1.04     0.287      0.97      23.3      34.8      96%                      ✓
                                                                                                     inspired
*G-CU_SIRS x CMU_
                               5616      1.04     0.331      1.20      76.8     114.2      92%      Recombination
climate_baseline
                                                                                                     Scientist-
G-NU-PGF_FLUH                  5616      1.06     0.330      1.03      62.7      89.8      77%                      ✗
                                                                                                     inspired
MIGHTE-Nsemble                 5824      1.07     0.343      1.15      70.8     102.3      93%             CDC
*G-UGA_flucast-                                                                                      Scientist-
                               5824      1.07     0.336      1.27      76.4     113.5      85%                      G
                                                                                                                    #
INFLAenza                                                                                            inspired
MIGHTE-Joint                   4992      1.07     0.313      1.10      59.2      85.4      97%             CDC
UGA_flucast-
                               5408      1.08     0.339      1.01      65.1     101.5      91%             CDC
Scenariocast
NEU_ISI-
                               5240      1.10     0.345      1.09      68.8      99.1      75%             CDC
AdaptiveEnsemble
G-multi-layer-SE               5616      1.13     0.367      1.32      83.1     122.9      87%         AI-led
                                                                                                     Scientist-
G-LANL_DBM v3                  3952      1.15     0.317      1.01      24.3      36.9      79%                      ✓
                                                                                                     inspired
                                                                                                     Scientist-
G-UMass_KCDE                   4784      1.15     0.326      1.31      61.2      92.6      97%                      ✓
                                                                                                     inspired
G-Cornell_JHU-                                                                                       Scientist-
                               4368      1.15     0.326      1.44      53.3      84.4      93%                      ✓
hierarchSIR_2                                                                                        inspired
                                                                                                     Scientist-
G-UGA_flucast_Copycat          5824      1.16     0.373      1.16      73.4     105.8      81%                      ✓
                                                                                                     inspired
G-CMU_climate_baseline
                               2912      1.18     0.395      1.23     131.6     200.3      85%      Recombination
x UGA_flucast_Copycat
                                                                                                     Scientist-
*G-UMass_Flusion               4784      1.19     0.334      0.99      46.6      75.0      98%                      ✓
                                                                                                     inspired
PSI-PROF_MOA                   5824      1.19     0.383      1.38      86.5     111.5      79%             CDC
CU-ARNB_Net                    5200      1.20     0.361      1.03      61.8      95.0      94%             CDC
NAU-FourCAT                    5616      1.20     0.380      1.00      58.4      91.3      96%             CDC
G-CMU_climate_baseline
x UGuelph_                     5616      1.21     0.400      1.15      76.5     106.3      79%      Recombination
CompositeCurve
PSI-PROF                       5824      1.22     0.389      1.30      78.9     114.1      96%             CDC
                                                                                                     Scientist-
G-CMU_climate_baseline         4784      1.23     0.347      1.19      55.1      75.6      98%                      ✓
                                                                                                     inspired
G-CU_SIRS x UVA_
                               5824      1.25     0.390      1.02      62.8      92.8      95%      Recombination
Gaussian_processes
                                                                                                     Scientist-
G-NU-PGF_FLUH v2               4160      1.25     0.347      1.11      31.4      44.3      89%                      ✓
                                                                                                     inspired




                                                                                                                        27

## Page 28

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                         Rel.     Mean                                                            Replica
                                 n                           Rel.     Mean                 95%
Model                                    log       log                           MAE                       Type    judg-
                               tasks                         WIS      WIS                  Cov.
                                         WIS      WIS                                                              ment
G-Time_Series_to_
Vision_Transfer_               5616      1.30     0.404      1.86     113.0     166.0      83%         AI-led
Learning
G-CFA_Pyrenew_Pyrenew_                                                                               Scientist-
                               5824      1.32     0.439      1.39      90.4     129.4      86%                      ✓
H_Flu                                                                                                inspired
                                                                                                     Scientist-
G-PSI-PROF_MOA v2              4576      1.32     0.372      1.19      49.2      63.7     100%                      ✓
                                                                                                     inspired
                                                                                                     Scientist-
G-UMass-ar6_pooled             5616      1.34     0.438      1.35      80.9     112.2      87%                      ✓
                                                                                                     inspired
                                                                                                     Scientist-
G-PSI_PROF                     5824      1.36     0.468      1.31      85.0     116.6      87%                      ✓
                                                                                                     inspired
                                                                                                     Scientist-
G-CMU_timeseries               4784      1.36     0.386      1.40      68.9      94.1      69%                      ✓
                                                                                                     inspired
G-Cornell_JHU-                                                                                       Scientist-
                               3952      1.44     0.396      1.67      39.7      59.8      93%                      ✓
hierarchSIR v4                                                                                       inspired
G-UGuelph_                                                                                           Scientist-
                               5824      1.51     0.509      1.49      95.1     130.8      71%                      ✓
CompositeCurve                                                                                       inspired
                                                                                                        CDC
FluSight-baseline              5824      1.63     0.530      1.51      94.8     123.2      87%
                                                                                                      baseline
G-UVA_Gaussian_                                                                                      Scientist-
                               4784      1.69     0.475      1.82      86.0     115.4      83%                      ✓
processes                                                                                            inspired
G-Cornell_JHU-                                                                                       Scientist-
                               3952      1.85     0.511      1.26      30.3      46.0      76%                      G
                                                                                                                    #
hierarchSIR v3                                                                                       inspired
                                                                                                     Scientist-
G-LANL_DBM                     4368      1.87     0.524      1.75      62.2      97.1      91%                      ✗
                                                                                                     inspired
                                                                                                     Scientist-
G-NU-PGF_FLUH v4               3952      2.33     0.631      2.01      47.6      65.6      76%                      G
                                                                                                                    #
                                                                                                     inspired




                                                                                                                        28

## Page 29

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 2 | National weekly observed influenza hospitalizations (black) and
Google_SAI-FluEns forecast submissions by jurisdiction over the 2025–26 season with median (dark
blue points) and corresponding 50% and 95% prediction intervals (blue shaded regions). Only every
second set of submitted horizon forecasts is plotted for improved readability. See Fig. 3a for a larger
example forecast plot for California, including all reference dates.




                                                                                                          29

## Page 30

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 3 | Season-average forecasting skill by jurisdiction for FluSight Forecast
Hub-submitting models. Each row represents a US jurisdiction and each marker a model’s mean log
WIS for that jurisdiction (lower is better; jurisdictions ordered alphabetically). Red circles show
eligible hub-submitting models—those meeting the inclusion criteria (≥ 80% task coverage); the CDC
hub ensemble and baseline are shown as red squares and Google_SAI-FluEns as blue diamonds.


Supplementary Table 3 | Mean log WIS by model and prediction horizon for models submitting
to FluSight Forecast Hub. Models are ranked by the sum of mean log WIS at horizons 0 and 1
(ascending). Within each horizon column, cells are shaded independently from green (lowest log
WIS, best performance) to red (highest log WIS, worst performance); colors are not comparable
across columns. The n tasks column reports total number of scored forecast tasks submitted across all
horizons. Two CFA_Pyrenew models that do not submit forecasts for all four horizons are included;
empty cells indicate horizons for which no forecast was submitted.

         Model                                  n tasks         0             1             2               3
         CMU-TimeSeries                          5,616       0.2017        0.2786        0.3429           0.4004
         UGA_flucast-INFLAenza                   5,408       0.2007        0.2802        0.3479           0.4031
         Google_SAI-FluEns                       5,824       0.2088        0.2739        0.3286           0.3756
         FluSight-trained_mean                   5,824       0.2010        0.2831        0.3502           0.4085



                                                                                                                   30

## Page 31

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Model                                  n tasks         0             1             2               3
FluSight-HJudge_ensemble                5,824       0.2047        0.2852        0.3491           0.3961
UMass-flusion                           5,616       0.2149        0.2847        0.3464           0.4092
OHT_JHU-nbxd                            5,824       0.2138        0.2902        0.3435           0.3780
FluSight-trained_med                    5,824       0.2101        0.2971        0.3633           0.4159
UVAFluX-FS_OptimWISE                    4,992       0.2236        0.2865        0.3261           0.3501
FluSight-ensemble                       5,824       0.2112        0.2995        0.3706           0.4241
MIGHTE-Joint                            4,992       0.2134        0.2978        0.3510           0.3905
NAU-vulPES                              5,824       0.2129        0.2992        0.3630           0.4111
FluSight-lop_norm                       5,824       0.2203        0.3055        0.3769           0.4282
CFA_Pyrenew-Pyrenew_HE_Flu              2,398       0.2174        0.3158
UGA_flucast-Scenariocast                5,408       0.2253        0.3200        0.3847           0.4264
MIGHTE-Nsemble                          5,824       0.2334        0.3178        0.3780           0.4410
UGA_CEID-auto_AVG_LB                    5,408       0.2259        0.3353        0.4589           0.5705
NEU_ISI-AdaptiveEnsemble                5,240       0.2506        0.3273        0.3872           0.4208
PSI-PROF_MOA                            5,824       0.2372        0.3503        0.4367           0.5082
UGA_flucast-Copycat                     5,824       0.2410        0.3571        0.4482           0.5202
CU-ARNB_Net                             5,200       0.2504        0.3512        0.4108           0.4296
PSI-PROF                                5,824       0.2477        0.3562        0.4428           0.5101
NAU-FourCAT                             5,616       0.2574        0.3530        0.4323           0.4783
Gatech-ensemble_prob                    5,660       0.2476        0.3700        0.4685           0.5425
CEPH-Rtrend_fluH                        5,824       0.2583        0.3600        0.4815           0.6176
MOBS-EpyStrain_Flu                      5,209       0.2590        0.3659        0.4680           0.5559
Gatech-ensemble_stat                    5,824       0.2410        0.3855        0.4998           0.6007
NEU_ISI-FluBcast                        5,088       0.2490        0.3892        0.4912           0.5682
UVAFluX-Ensemble                        5,772       0.2691        0.3816        0.4836           0.5480
MOBS-GLEAM_RL_FLUH                      5,696       0.2701        0.3861        0.4790           0.5574
NAU-epymorph                            5,824       0.2841        0.3795        0.4509           0.4963
CFA_Pyrenew-Pyrenew_H_Flu               2,814       0.2678        0.4174
UMass-AR2                               5,772       0.2926        0.4210        0.5282           0.6260
Cornell_JHU-hierarchSIR                 5,824       0.3298        0.4174        0.4944           0.5567
UNC_IDD-InfluPaint                      5,712       0.3187        0.4314        0.5232           0.5789
FluSight-baseline                       5,824       0.3103        0.4694        0.6139           0.7279
VTSanghani-PRIME                        4,953       0.3239        0.4592        0.5560           0.6385
CU-ensemble                             5,824       0.3520        0.4342        0.4971           0.5469
NIH-Flu_ARIMA                           4,876       0.3417        0.4562        0.5203           0.5699
LosAlamos-DoSiDo                        5,616       0.3392        0.5181        0.6628           0.7812
SigSci-TSENS                            4,752       0.3579        0.5088        0.6031           0.6668
UM-DeepOutbreak                         5,200       0.3444        0.5413        0.6536           0.7131
LosAlamos-ThinMint                      5,616       0.4082        0.5349        0.6483           0.7349


                                                                                                          31

## Page 32

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



         Model                                  n tasks         0             1             2               3
         LosAlamos_NAU-CModel_Flu                5,820       0.4315        0.5798        0.7161           0.8241
         UGA_CEID-Walk                           5,356       0.4351        0.5816        0.7034           0.8004




Supplementary Figure 4 | Log WIS decomposition into underprediction, dispersion, and
overprediction for the top 15 ranked eligible models submitting scorable predictions for ≥ 80% of the
task space to the CDC’s FluSight Forecast Hub for the 2025-26 season. Models listed in order of
ascending absolute WIS (i.e., not considering number of submitted tasks). a. Absolute WIS
contributions for each model. b. WIS contributions normalized to one, with number of tasks
submitted by each model on the right.




                                                                                                                   32

## Page 33

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 5 | Standardized log WIS rank distributions of top 15 ranked eligible models
submitting scorable predictions for ≥ 80% of the task space to the CDC’s FluSight Forecast Hub for
the 2025-26 season. A standardized rank of one indicates that the model had the best log WIS for
that particular task (location, target, and horizon for that reference date), and a value of zero
indicates it had the worst log WIS of submitting models. Density plots show interpolated
distributions of standardized ranks achieved by each model for every forecast. Quartiles are colored
from purple (bottom quarter, i.e., worst model ranks), through blue and light green to bright green
(top quarter, i.e., best model ranks). Medians are represented by vertical white lines. Models are
ordered by lowest quartile, with models that rarely had a low rank near the top.
Google_SAI-FluEnsis outlined in dark blue.


2. COVID-19

This section includes analyses for COVID-19 forecast models, analyzed between 13 December 2025
and 27 May 2026 (25 reference dates, covering a total of 5,200 possible prediction tasks). Analyses
are restricted to models submitting for ≥ 80% of the required task space, i.e., ≥ 4, 160 tasks (unless
otherwise specified). Under this criterion, 12 hub-submitting models are eligible for analysis out of a
total of 17 models which submitted at least one task prediction to COVIDHub this season.




                                                                                                          33

## Page 34

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Supplementary Table 4 | Summary performance of ERA-generated component models and the
top-ranked eligible models submitting to COVIDHub. Model names prefixed by * are included in
Google_SAI-Ensemble; the Type column labels each ERA model as Scientist-inspired, Recombination,
or AI-led, while hub models are marked CDC (or CDC ensemble). Columns report, per model: the
number of scored tasks; pairwise relative log WIS and WIS (relative to the COVIDHub ensemble = 1);
mean log WIS and mean WIS; mean absolute error of the median forecast (MAE); and empirical
coverage of the 95% prediction interval (95% Cov.). The absolute-error columns (Mean log WIS,
Mean WIS, MAE) are shaded independently from green (lowest, best) to red (highest, worst) across
models; the pairwise relative columns use a diverging scale centered at one, where values below one
(green) indicate better and above one (red) worse performance than the ensemble; 95% coverage
is left unshaded, as its target is ≈95% rather than a minimum or maximum. Models are ranked by
pairwise relative log WIS (ascending). For each pair of models, pairwise relative score ratios are
calculated over the intersection of tasks both models submitted, then geometrically averaged across
all opponents, so the metric is not affected by differences in the set of tasks each model chose to
forecast 23 . Because pairwise relative WIS is computed on the task overlap between each pair of
models, which varies across pairs, a model can have a lower mean log WIS than another yet a higher
pairwise relative log WIS.

                                             Rel.      Mean
                                      n                          Rel.      Mean                95%
     Model                                   log        log                          MAE                     Type
                                    tasks                        WIS       WIS                 Cov.
                                             WIS       WIS
     Google_SAI-Ensemble            5200     0.97      0.235     0.88      12.6       19.5      92%          CDC
     *G-CMU_TimeSeries-UMass_
                              5200           0.99      0.241     0.95      13.6       20.2      86%       Recombination
     gbqr
     *G-CADPH-CovidCAT_                                                                                    Scientist-
                                    3536     0.99      0.263     0.91      10.2       15.0      94%
     Ensemble                                                                                              inspired
                                                                                                             CDC
     CovidHub-ensemble              5200     1.00      0.243     1.00      14.5       22.6      93%
                                                                                                           ensemble
     UGA_flucast-INFLAenza          5200     1.00      0.245     0.96      14.2       21.5      88%          CDC
     *G-DeepResearch_
                              5200           1.03      0.247     0.90      12.6       19.2      86%         AI-led
     CounterfactualSimulation
                                                                                                           Scientist-
     *G-UM-DeepOutbreak             4368     1.04      0.257     0.90      10.6       15.9      87%
                                                                                                           inspired
                                                                                                           Scientist-
     *G-UMass-gbqr                  4368     1.05      0.260     0.97      11.3       16.6      85%
                                                                                                           inspired
     CMU-TimeSeries                 5200     1.06      0.256     1.08      15.4       23.6      93%          CDC
     G-JHU_CSSE-CSSE_                                                                                      Scientist-
                                    4160     1.06      0.267     1.04      11.6       17.8      95%
     Ensemble                                                                                              inspired
     *G-DeepResearch_
                              5200           1.09      0.263     0.97      13.9       20.1      77%         AI-led
     RegimeSwitchingDetection
                                                                                                           Scientist-
     *G-MOBS-GLEAM_COVID            4368     1.11      0.274     1.01      11.8       18.2      94%
                                                                                                           inspired
     *G-CMU_climate_baseline-
                              5200           1.14      0.274     1.12      16.0       23.8      92%       Recombination
     UMass_ar6_pooled
                                                                                                           Scientist-
     G-UGA_flucast-INFLAenza        4160     1.14      0.284     1.11      12.3       18.4      88%
                                                                                                           inspired
     CEPH-Rtrend_covid              5200     1.16      0.283     1.17      17.1       26.2      88%          CDC


                                                                                                                          34

## Page 35

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                         Rel.      Mean
                                  n                          Rel.      Mean                95%
Model                                    log        log                          MAE                     Type
                                tasks                        WIS       WIS                 Cov.
                                         WIS       WIS
                                                                                                       Scientist-
G-UMass-ar6_pooled              4160     1.18      0.294     1.09      12.1       18.9      94%
                                                                                                       inspired
                                                                                                       Scientist-
G-CMU-TimeSeries                4160     1.18      0.295     1.14      12.6       19.5      97%
                                                                                                       inspired
                                                                                                       Scientist-
G-Metaculus-cp                  4160     1.20      0.300     1.16      12.8       19.6      87%
                                                                                                       inspired
CFA-EpiAutoGP                   4604     1.22      0.294     1.33      18.2       28.2      89%          CDC
*G-CEPH_Rtrend_covid-
                                5200     1.22      0.293     1.13      16.1       24.3      82%       Recombination
CMU_climate_baseline
UMass-gbqr                      5148     1.24      0.301     1.25      17.8       27.0      86%          CDC
UMass-ar6_pooled                5148     1.28      0.310     1.38      19.0       29.0      95%          CDC
                                                                                                       Scientist-
G-CFA-EpiAutoGP                 4160     1.29      0.321     1.26      13.9       21.0      97%
                                                                                                       inspired
*G-NEU_ISI-                                                                                            Scientist-
                                4368     1.31      0.321     1.05      12.3       18.8      90%
AdaptiveEnsemble                                                                                       inspired
                                                                                                       Scientist-
G-CEPH-Rtrend_covid             4160     1.42      0.352     1.37      15.0       23.0      88%
                                                                                                       inspired
OHT_JHU-nbxd                    5200     1.43      0.346     1.49      21.7       32.4      68%          CDC
                                                                                                         CDC
CovidHub-baseline               5200     1.46      0.354     1.28      18.6       26.5      96%
                                                                                                       baseline
UM-DeepOutbreak                 4576     1.66      0.392     1.58      22.8       33.6      92%          CDC




                                                                                                                      35

## Page 36

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 6 | National weekly observed COVID-19 hospitalizations (black) and
Google_SAI-Ensemble forecast submissions by jurisdiction over the 2025–26 season with median
(dark blue points) and corresponding 50% and 95% prediction intervals (blue shaded regions). Only
every second set of submitted horizon forecasts is plotted for improved readability. See Fig. 3a for a
larger example forecast plot for California, including all reference dates.




                                                                                                          36

## Page 37

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 7 | Season-average forecasting skill by jurisdiction for COVIDHub-submitting
models. Each row represents a US jurisdiction and each marker a model’s mean log WIS for that
jurisdiction (lower is better; jurisdictions ordered alphabetically). Red circles show eligible
hub-submitting models—those meeting the inclusion criteria (≥ 80% task coverage); the CDC hub
ensemble and baseline are shown as red squares and Google_SAI-Ensemble as blue diamonds.


Supplementary Table 5 | Mean log WIS by model and prediction horizon for models submitting
to the CDC’s COVIDHub. Models are ranked by the sum of mean log WIS at horizons 0 and 1
(ascending). Within each horizon column, cells are shaded independently from green (lowest log
WIS, best performance) to red (highest log WIS, worst performance); colors are not comparable
across columns. The n tasks column reports total number of scored forecast tasks submitted across all
horizons. Two CFA_Pyrenew models that do not submit forecasts for all four horizons are included;
empty cells indicate horizons for which no forecast was submitted.

         Model                                  n tasks         0             1             2               3
         CFA_Pyrenew-Pyrenew_HE_COVID            2,354       0.1768        0.2191
         Google_SAI-Ensemble                     5,200       0.1897        0.2128        0.2501           0.2869
         CovidHub-ensemble                       5,200       0.1864        0.2192        0.2657           0.3017
         UGA_flucast-INFLAenza                   5,200       0.1940        0.2278        0.2649           0.2925


                                                                                                                   37

## Page 38

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



         Model                                  n tasks         0             1             2               3
         CMU-TimeSeries                          5,200       0.2060        0.2389        0.2757           0.3037
         CEPH-Rtrend_covid                       5,200       0.2183        0.2556        0.3076           0.3510
         UMass-gbqr                              5,148       0.2108        0.2655        0.3344           0.3956
         CFA-EpiAutoGP                           4,604       0.2134        0.2658        0.3236           0.3722
         UMass-ar6_pooled                        5,148       0.2244        0.2758        0.3396           0.4032
         CFA_Pyrenew-Pyrenew_H_COVID             2,520       0.2315        0.3116
         CovidHub-baseline                       5,200       0.2591        0.3236        0.3917           0.4423
         OHT_JHU-nbxd                            5,200       0.2774        0.3249        0.3711           0.4100
         UM-DeepOutbreak                         4,576       0.2728        0.3559        0.4345           0.5035




Supplementary Figure 8 | Log WIS decomposition into underprediction, dispersion, and
overprediction for the top 15 ranked eligible models submitting scorable predictions for ≥ 80% of the
task space to the CDC’s COVIDHub for the 2025-26 season. Models listed in order of ascending
absolute WIS (i.e., not considering number of submitted tasks). a. Absolute WIS contributions for
each model. b. WIS contributions normalized to one, with number of tasks submitted by each model
on the right.




                                                                                                                   38

## Page 39

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 9 | Standardized log WIS rank distributions of top 12 ranked eligible models
submitting scorable predictions for ≥ 80% of the task space to the CDC’s COVIDHub for the 2025-26
season. A standardized rank of one indicates that the model had the best log WIS for that particular
task (location, target, and horizon for that reference date), and a value of zero indicates it had the
worst log WIS of submitting models. Density plots show interpolated distributions of standardized
ranks achieved by each model for every forecast. Quartiles are colored from purple (bottom quarter,
i.e., worst model ranks), through blue and light green to bright green (top quarter, i.e., best model
ranks). Medians are represented by vertical white lines. Models are ordered by lowest quartile, with
models that rarely had a low rank near the top. Google_SAI-Ensemble is outlined in dark blue.


3. RSV

Here we provide analyses for RSV forecast models, analyzed between 3 January and 27 May 2026 (22
reference dates, covering a total of 4, 576 maximum forecast tasks per submitting model). Analyses
are restricted to models submitting for ≥ 80% of the required task space, i.e., ≥ 3, 660 tasks (unless
otherwise specified). Under this criterion, four hub-submitting models are eligible for analysis out of
a total of seven models which submitted at least one task prediction to RSVHub this season.




                                                                                                          39

## Page 40

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Supplementary Table 6 | Summary performance of ERA-generated component models and the
top-ranked eligible models submitting to RSVHub. Model names prefixed by * are included in
Google_SAI-RSVEns; the Type column labels each ERA model as Scientist-inspired, Recombination, or
AI-led, while hub models are marked CDC (or CDC ensemble). Columns report, per model: the number
of scored tasks; pairwise relative log WIS and WIS (relative to the RSVHub ensemble = 1); mean log
WIS and mean WIS; mean absolute error of the median forecast (MAE); and empirical coverage of the
95% prediction interval (95% Cov.). The absolute-error columns (Mean log WIS, Mean WIS, MAE) are
shaded independently from green (lowest, best) to red (highest, worst) across models; the pairwise
relative columns use a diverging scale centered at one, where values below one (green) indicate
better and above one (red) worse performance than the ensemble; 95% coverage is left unshaded,
as its target is ≈95% rather than a minimum or maximum. Models are ranked by pairwise relative
log WIS (ascending). For each pair of models, pairwise relative score ratios are calculated over the
intersection of tasks both models submitted, then geometrically averaged across all opponents, so
the metric is not affected by differences in the set of tasks each model chose to forecast 23 . Because
pairwise relative WIS is computed on the task overlap between each pair of models, which varies
across pairs, a model can have a lower mean log WIS than another yet a higher pairwise relative log
WIS.

                                             Rel.      Mean
                                      n                           Rel.     Mean                 95%
     Model                                   log        log                          MAE                   Type
                                    tasks                         WIS      WIS                  Cov.
                                             WIS       WIS
     Google_SAI-RSVEns              4576     0.90      0.238     0.87      14.7       21.2      85%         CDC
     *G-general_instruction_
                                    4576     0.92      0.244     0.87      14.7       21.4      86%        AI-led
     2
     *G-general_instruction_
                                    4576     0.98      0.256     0.99      16.3       22.4      80%        AI-led
     lgbm
                                                                                                            CDC
     RSVHub-ensemble                4576     1.00      0.261     1.00      16.4       25.3      87%
                                                                                                          ensemble
     CEPH-Rtrend_rsv                4576     1.24      0.313     1.25      19.8       28.4      78%         CDC
                                                                                                            CDC
     RSVHub-baseline                4576     1.33      0.330     1.14      18.3       27.8      93%
                                                                                                          baseline




                                                                                                                     40

## Page 41

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 10 | National weekly observed RSV hospitalizations (black) and
Google_SAI-RSVEns forecast submissions by jurisdiction over the 2025–26 season with median (dark
blue points) and corresponding 50% and 95% prediction intervals (blue shaded regions). Only every
second set of submitted horizon forecasts is plotted for improved readability. See Fig. 3a for a larger
example forecast plot for California, including all reference dates.




                                                                                                          41

## Page 42

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Figure 11 | Season-average forecasting skill by jurisdiction for RSVHub-submitting
models. Each row represents a US jurisdiction and each marker a model’s mean log WIS for that
jurisdiction (lower is better; jurisdictions ordered alphabetically). Red circles show eligible
hub-submitting models—those meeting the inclusion criteria (≥ 80% task coverage); the CDC hub
ensemble and baseline are shown as red squares and Google_SAI-RSVEns as blue diamonds.


Supplementary Table 7 | Mean log WIS by model and prediction horizon for models submitting to
the CDC’s RSVHub. Models are ranked by the sum of mean log WIS at horizons 0 and 1 (ascending).
Within each horizon column, cells are shaded independently from green (lowest log WIS, best
performance) to red (highest log WIS, worst performance); colors are not comparable across columns.
The n tasks column reports total number of scored forecast tasks submitted across all horizons. Two
CFA_Pyrenew models that do not submit forecasts for all four horizons are included; empty cells
indicate horizons for which no forecast was submitted.

         Model                                  n tasks         0             1             2               3
         CFA_Pyrenew-Pyrenew_HE_RSV              1,984       0.1768        0.2222
         Google_SAI-RSVEns                       4,576       0.1888        0.2224        0.2530           0.2882
         RSVHub-ensemble                         4,576       0.1864        0.2309        0.2899           0.3358
         CEPH-Rtrend_rsv                         4,576       0.2182        0.2821        0.3430           0.4080


                                                                                                                   42

## Page 43

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



         Model                                  n tasks         0             1             2               3
         CFA_Pyrenew-Pyrenew_H_RSV               2,234       0.2121        0.2891
         RSVHub-baseline                         4,576       0.2315        0.2916        0.3603           0.4357




Supplementary Figure 12 | Log WIS decomposition into underprediction, dispersion, and
overprediction for the top 15 ranked eligible models submitting scorable predictions for ≥ 80% of the
task space to the CDC’s RSVHub for the 2025-26 season. Models listed in order of ascending absolute
WIS (i.e., not considering number of submitted tasks). a. Absolute WIS contributions for each model.
b. WIS contributions normalized to one, with number of tasks submitted by each model on the right.




Supplementary Figure 13 | Standardized log WIS rank distributions of ranked eligible models
submitting scorable predictions for ≥ 80% of the task space to the CDC’s RSVHub for the 2025-26
season. A standardized rank of one indicates that the model had the best log WIS for that particular
task (location, target, and horizon for that reference date), and a value of zero indicates it had the
worst log WIS of submitting models. Density plots show interpolated distributions of standardized
ranks achieved by each model for every forecast. Quartiles are colored from purple (bottom quarter,
i.e., worst model ranks), through blue and light green to bright green (top quarter, i.e., best model
ranks). Medians are represented by vertical white lines. Models are ordered by lowest quartile, with
models that rarely had a low rank near the top. Google_SAI-RSVEns is outlined in dark blue. Note
that, with only four models considered, an invisible Q4 (Google_SAI-RSVEns) implies that in more
than 25% of cases, the model ranked first, while an invisible Q1 (RSVHub-baseline) implies that the
model had zero rank in more than 25% of considered cases.




                                                                                                                   43

## Page 44

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



C. Retrospective Optimization Metric Exploration Extended Results




Supplementary Figure 14 | Influence of Hill-climbing Metrics on Search Stability and
Generalization. Each column represents a set of ERA experiments with the objective function one of
three metrics: CRPS, log-scale CRPS and Log Score. Five experiments were conducted for each metric
(faint lines) and, for each experiment, resulting forecasts were scored using each of the three metrics
on both an in-sample validation set (purple lines) and an out-of-sample test set (orange lines). Each
line tracks the cumulative best score of the ERA search across 2,500 nodes (𝑥 -axis). The mean values
across experiments are highlighted (bold lines). Dashed horizontal lines represent the best mean
score across all optimization experiments for that specific metric. The mean validation score lines are
monotonically decreasing when the optimized score and the evaluation metric agree because we
track the cumulative best-scoring node. However, the test score of that same node need not decrease
monotonically, and a rising test curve concurrent with a still-falling validation curve is a diagnostic
signal of overfitting to the validation period. The persistent vertical gap between validation and test
lines reflects a difference in prediction difficulty between the two seasons rather than necessarily a
modeling failure.




                                                                                                          44

## Page 45

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Supplementary Table 8 | Forecast quality statistics for models discovered under each optimization
metric, evaluated on the retrospective influenza test set (Fig. 1) across all jurisdictions. Values
are means ± standard deviations across five independent search replicas. Mean Bias: average
difference between predicted median and observed admissions (negative =⇒ underprediction).
Prop. Under/Over: proportion of predictions where the median falls below or above the observed
value. Mean 50% PI Width: average width of the 50% prediction interval.

 Optimization        Mean            Prop.           Prop.          50% PI                           Log    Log
                                                                                     CRPS
    Metric           Bias            Under           Over           Width                           CRPS   Score
CRPS           -38.0 ± 8.6 0.55 ± 0.02 0.43 ± 0.03 136.8 ± 31.5 45.8 ± 2.9 0.41 ± 0.03 16.4 ± 8.9
Log-scale CRPS −39.0 ± 6.8 0.56 ± 0.03 0.42 ± 0.03 149.0 ± 18.5 47.5 ± 3.4 0.39 ± 0.03 9.9 ± 3.0
Log score      −93.2 ± 84.8 0.66 ± 0.18 0.32 ± 0.18 188.8 ± 36.0 60.7 ± 10.8 0.57 ± 0.18 5.1 ± 0.4


D. Retrospective Fidelity Extended Results and Judge Prompts

LLM Judge Instructions

  In-loop LLM Judge Prompt

  You are evaluating whether a forecasting implementation follows the core principles of a specified method.
  METHOD INSTRUCTION: {method_instruction}
  IMPLEMENTATION CODE: {code_str}
  Evaluate whether the implementation:
     • Follows the core methodology described in the instruction.
     • Maintains the essential principles of the method (even if making improvements).
     • Doesn’t deviate into a completely different approach.
  Consider that some practical adaptations may be necessary (e.g., using provided dataframes instead of
  external APIs), but the algorithmic approach and core principles should be preserved.
  Respond with:
  SCORE: A number from 0-10 (10 = perfectly follows method, 0 = completely different approach)
  Format: SCORE: X




                                                                                                                   45

## Page 46

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Supplementary Table 9 | Summary of search performance and instruction-following fidelity for
models generated retrospectively. The Judge column indicates whether the automated in-loop judge
was active during the search. For each run, the final model was selected according to the selection
score defined in Equation (3). Instruction-following outcomes are reported as counts of Match (M),
Partial Match (PM), and No Match (NM) across three independent runs. Mean selection score (SS) is
reported as mean ± std for the best node, selected by the same metric. Lower values indicate better
performance on validation and test periods.

Prompted Method                 Gemini Version Judge Outcomes (M/PM/NM) SS (mean ± std)
                        2.5 Flash                       No                   0/3/0                   179.09 ± 11.53
                        2.5 Flash                       Yes                  1/1/1                   411.97 ± 207.36
Cornell_JHU-hierarchSIR
                        3 Flash                         No                   1/2/0                   158.60 ± 15.33
                        3 Pro                           No                   3/0/0                   140.62 ± 11.93
                                2.5 Flash               No                   0/3/0                   236.06 ± 83.69
                                2.5 Flash               Yes                  0/3/0                   205.11 ± 82.40
NU-PGF_FLUH
                                3 Flash                 No                   0/3/0                   153.97 ±  5.22
                                3 Pro                   No                   0/3/0                   140.09 ± 12.76
                                2.5 Flash               No                   3/0/0                   291.38 ± 208.43
                                2.5 Flash               Yes                  3/0/0                   167.62 ± 17.72
UMass-gbqr
                                3 Flash                 No                   2/1/0                   166.95 ±   8.91
                                3 Pro                   No                   2/1/0                   155.08 ±   5.47
                                2.5 Flash               No                   1/2/0                   316.16 ± 110.19
                                2.5 Flash               Yes                  3/0/0                   196.51 ± 37.95
UGA_flucast-INFLAenza
                                3 Flash                 No                   1/2/0                   176.55 ±   4.53
                                3 Pro                   No                   0/3/0                   137.78 ± 18.58


Supplementary Table 10 | Comparison of Gemini 2.5 Flash performance with and without the
in-loop judge. The Score column reports the selection score (3) over the validation and test periods.
Judgment refers to a post-hoc specialized LLM evaluation of whether the output code correctly
follows instructions (‘Match’), partially follows instructions (‘Partial Match’) or does not follow given
instructions (‘No Match’).

                                         No Judge                                        In-loop Judge
Prompted Method
                             Nodes Runtime Score Judgment                      Nodes Runtime Score Judgment

                         927           2488.21 176.14 Partial Match 2031                2511.67 172.54 No Match
Cornell_JHU-hierarchSIR 1017           2496.71 169.33 Partial Match  701                2499.10 531.69 Match
                         341           2495.12 191.81 Partial Match  357                2489.63 531.69 Partial Match
                              2500      219.94 332.31 Partial Match 1742                2499.13 166.94 Partial Match
NU-PGF_FLUH                   2500      187.12 195.42 Partial Match  872                2497.58 148.72 Partial Match
                              2500      254.04 180.44 Partial Match  276                2494.35 299.68 Partial Match
                              2498      120.64 207.47 Partial Match 2500                1020.40 185.45 Match
UGA_flucast-INFLAenza         2500      105.51 427.79 Partial Match 2500                1172.44 238.76 Match
                              2500       79.68 313.21 Match         2500                 989.20 165.32 Match
                               912     2492.3 183.02 Match                       427    2491.09 147.17 Match
UMass-gbqr                    1121     2499.94 159.44 Match                      467    2493.92 177.14 Match
                              2500       62.93 531.67 Match                      632    2494.53 178.55 Match



                                                                                                                  46

## Page 47

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search




Supplementary Table 11 | Comparison of instruction-following capability and performance of ‘best-
node’ model codes when ERA is used with different Gemini tiers. Selection score SS (3) is reported
for all runs, lower is better. Judgment refers to a post-hoc specialized LLM evaluation of whether the
output code correctly follows instructions (‘Match’), partially follows instructions (‘Partial Match’) or
does not follow given instructions (‘No Match’).

 Prompted Method                Model                         Nodes       Runtime (hr)          SS        Judgment
                                gemini-2.5-flash                927          2488.21          176.14      Partial Match
                                                                341          2495.12          191.81      Partial Match
                                                               1017          2496.71          169.33      Partial Match
                                gemini-3-flash-preview         1267          2498.22          148.98      Partial Match
 Cornell_JHU-hierarchSIR                                        747          2494.13          176.27      Partial Match
                                                               1440          2499.55          150.54      Match
                                gemini-3-pro-preview            344          2497.31          138.28      Match
                                                                394          2499.68          153.54      Match
                                                                446          2490.9           130.03      Match
                                gemini-2.5-flash               2500           219.94          332.31      Partial Match
                                                               2500           187.12          195.42      Partial Match
                                                               2500           254.04          180.44      Partial Match
                                gemini-3-flash-preview         2500           106.35          150.59      Partial Match
 NU-PGF_FLUH                                                   2500           125.49          159.98      Partial Match
                                                               2500           120.35          151.35      Partial Match
                                gemini-3-pro-preview           2500           280.73          126.65      Partial Match
                                                               2500          1930.41          141.59      Partial Match
                                                               2500          1478.84          152.04      Partial Match
                                gemini-2.5-flash               2498           120.64          207.47      Partial Match
                                                               2500           105.51          427.79      Partial Match
                                                               2500            79.68          313.21      Match
                                gemini-3-flash-preview         2458            89.8           181.22      Partial Match
 UGA_flucast-INFLAenza                                         2370            73.82          172.17      Partial Match
                                                               2386           114.83          176.26      Match
                                gemini-3-pro-preview           2500           156.67          145         Partial Match
                                                               2500           115.5           151.67      Partial Match
                                                                956          2493.22          116.67      Partial Match
                                gemini-2.5-flash                912          2492.3           183.02      Match
                                                               1121          2499.94          159.44      Match
                                                               2500            62.93          531.67      Match
                                gemini-3-flash-preview          851          2498.52          159.9       Match
 UMass-gbqr                                                     997          2497.47          176.96      Match
                                                                790          2498.76          164         Partial Match
                                gemini-3-pro-preview            358          2496.17          149.91      Partial Match
                                                                442          2497.78          160.8       Match
                                                                353          2495.51          154.53      Match




                                                                                                                          47

## Page 48

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



E. Epiforge Reporting Guidelines

Supplementary Table 12 | EPIFORGE 2020 reporting checklist. Recommended reporting items for
epidemic forecasting and prediction research, following Pollett et al. 41 .

   #    Checklist item                                                Location in manuscript
   1    Describe the study as forecast or prediction                  Title; Abstract.
        research in at least the title or abstract.
   2    Define purpose of study and forecasting targets.              Introduction; Methods (Section 1);
                                                                      Fig. 1a–c.
   3    Fully document the methods.                                   Methods (Sections 1–6); Figs. 1–2;
                                                                      Supplementary Fig. 1.
   4    Identify whether forecasts were performed                     Methods (Sections 1, 5, and 6);
        prospectively, in real time, and/or                           Results.
        retrospectively.
   5    Explicitly describe the origin of input source                Methods (Sections 1 and 5.1); Data
        data, with references.                                        Availability.
   6    Provide source data with publication, or                      Data Availability.
        document reasons why this was not possible.
   7    Describe input data processing procedures.                    Methods (Sections 1 and 5.1).
   8    State and describe the model type, document                   Methods (Sections 4.1 and 5.1);
        model assumptions, including references.                      Fig. 4; Supplementary Sections 1, 2,
                                                                      and 3.
   9    Make the model code available.                                Code Availability.
   10   Describe model validation and justify the                     Methods (Sections 1 and 4.2);
        approach.                                                     Fig. 1d; Supplementary Table 1.
   11   Describe the forecast accuracy evaluation                     Methods (Section 2); Eqs. (1)–(2).
        method used, with justification.
   12   Where possible, compare model results to a                    Methods (Section 2); Results;
        benchmark or other comparator model, with                     Figs. 3b and 4.
        justification of comparator choice.
   13   Describe the forecast horizon, with justification             Methods (Section 1); Fig. 1a–c.
        of its length.
   14   Present and explain uncertainty of forecasting                Methods (Sections 1 and 2); Fig. 3a;
        results.                                                      Supplementary Figs. 2, 6, and 10.
   15   Briefly summarize the results in nontechnical                 Abstract; Results; Discussion.
        terms, including a nontechnical interpretation of
        forecast uncertainty.
   16   If results are published as a data object,                    Results; Code Availability.
        encourage a time-stamped version number.
   17   Describe weaknesses of the forecast, including                Discussion; Methods (Sections 1
        weaknesses specific to data quality and methods.              and 2).
   18   Comment on potential implications and impact                  Introduction; Discussion.
        for public health action and decision-making.
   19   Comment on generalizability across populations.               Discussion.




                                                                                                             48

## Page 49

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



F. Problem Statement Prompts
Each ERA experiment begins with a shared problem statement that describes the forecasting task, target,
available input data, evaluation procedure and metric; and specifies the required output format and
structure. The problem statement for all three pathogens follows a common template; only the target
variable, auxiliary data sources, and data-augmentation guidance differ across pathogens. Below we
reproduce the canonical prompt for influenza in full, followed by a summary of the infection-specific
variations for COVID-19 and RSV.


1. Canonical Problem Statement (influenza)

  Problem Statement: influenza
  Overview. Modelers at the CDC’s FluSight Forecast Hub are tasked with producing unconditional
  probabilistic forecasts for weekly influenza hospitalizations across the United States. This is a critical
  public health task, as these forecasts help inform resource allocation and policy decisions during flu season.
  The challenge is to create forecasts that characterize uncertainty across all reasonable future scenarios,
  not just a limited set of conditions.
  This task aims to develop a superhuman forecasting model for this problem. The input data is a time series
  of historical flu hospitalizations and related signals. The output must be a set of quantile forecasts for all
  50 states, Washington DC, and Puerto Rico, across multiple time horizons. The goal is to develop a model
  that is more accurate and better calibrated than those produced by leading human experts.
  Problem Statement & Deliverable. Your primary task is to create a forecasting model that predicts
  probabilistic forecasts of Total Influenza Hospital Admissions for every US state and jurisdiction.
  The goal is to create a model that achieves the lowest possible Weighted Interval Score (WIS) over a
  rolling-window evaluation.
  Your deliverable is a single Python function, fit_and_predict_fn, that takes in training and test data and
  returns a pandas DataFrame containing the required quantile predictions.
  Function Signature & Output Requirements. The forecasting model must be encapsulated within
  a function named fit_and_predict_fn with the following signature:
  def fit_and_predict_fn(
       train_x: pd.DataFrame,
       train_y: pd.Series,
       test_x: pd.DataFrame,
  ) -> pd.DataFrame:
       return test_y_hat_quantiles

  The returned DataFrame must have its index match the input test_x, columns named by quantile (e.g.
  quantile_0.01, quantile_0.5, quantile_0.975), and the predicted quantiles for any given row must be
  monotonically increasing.

  Dataset Description. The following data objects are available:
     • Primary Training Data: train_x (historical features), train_y (historical target: Total Influenza
       Admissions).
     • Historical Augmentation Data: ilinet_hhs, ilinet, ilinet_state — DataFrames containing ∼20
       years of historical Influenza-Like Illness (ILI) data, available only for dates before 2022-10-15.
     • Reference & Example Data: locations (geographic/population data), sample_submission_df
       (correct output format), example_train_x, example_train_y, example_test_x (small example
       DataFrames).

  Feature Definitions. target_end_date: Saturday of the epiweek; location_name: full state name;
  location: FIPS code; population: total population; Total Influenza Admissions: the target variable
  (available from late 2020 onward).




                                                                                                               49

## Page 50

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



  Augmenting Training Data with Historical ILINet Data. The core challenge is the limited history
  of the target variable. To overcome this, ∼20 seasons of historical ILINet data are provided. While not
  the same target, it is highly correlated and captures the essential seasonal dynamics of influenza. Two
  strategies are suggested:
  Strategy 1 — Standardize and Combine: (1) Apply a standardization method to both datasets indepen-
  dently to make the “shape” of the seasons comparable. (2) Treat the standardized historical ILINet data as
  additional, independent flu seasons and append them to the training data. (3) Train the model on this
  combined “library” of seasons.
  Strategy 2 — Learn a Transformation: (1) Identify the date range where both the target and the
  historical ILINet data overlap. (2) Use this overlapping period to learn a statistical transformation (e.g.
  linear regression, quantile mapping) that maps the ILINet data onto the same scale as Total Influenza
  Admissions. (3) Apply this transformation to the entire 20-year history to create a “synthetic” history for
  the target variable. (4) Train the final model on this augmented training set.

  Key Considerations.
     • Time Series Awareness: Handle seasonality, trends, and lags appropriately.
     • Calibration: Ensure predicted quantiles are well-calibrated.
     • Logging: Configure models to be quiet during training (verbose=0). Do not suppress critical
       warnings or tracebacks.

  Detailed Instructions. An expert has instructed the model to implement a specific method for this
  forecasting task. Minor improvements to the method are permitted, but the original core principles must
  be maintained. Before writing code, the model must explicitly list the 3–4 core principles of the prescribed
  method in a comment block, then implement accordingly.



2. Pathogen-specific Variations

The COVID-19 and RSV problem statements share the same function signature, output format,
evaluation metric (WIS), and key considerations as the influenza prompt above. The differences are
summarized below.
  COVID-19 Variations
     • Target variable: Total COVID-19 Admissions (replaces Total Influenza Admissions).
     • Forecast Hub: CDC CovidHub Forecast Hub (replaces FluSight).
     • No auxiliary historical data: The COVID-19 prompt does not include ILINet augmentation data
       or data-augmentation strategies. The model relies solely on the primary training data (train_x,
       train_y) and the reference/example data.
     • Simpler dataset: No ilinet_* DataFrames are provided.


  RSV Variations
     • Target variable: Total RSV Admissions (replaces Total Influenza Admissions).
     • Core challenge — Extreme Data Sparsity: For most states, the RSV target is only available from
       late 2024 onward, making this the most data-constrained of the three tasks. The prompt explicitly
       frames data sparsity as the central challenge and emphasizes “transfer of knowledge” from auxiliary
       datasets.
     • Richer auxiliary data: In addition to the ∼20-year ILINet history, the RSV prompt provides:
          – Total COVID-19 Admissions and Total Influenza Admissions columns in train_x (longer
             history than the RSV target).
          – Weekly percentage of ED visits due to RSV from the NSSP dataset (available from 2022 onward,
             but not for all locations, e.g. Puerto Rico and Missouri are missing).




                                                                                                                 50

## Page 51

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



     • Data-augmentation strategies (replacing the ILI-focused strategies in the flu prompt):
         – Strategy 1 — Transfer Learning from NSSP: Learn a mapping between the NSSP signal and
            the RSV target in their overlap period, then apply it to create a synthetic history.
         – Strategy 2 — Multi-Target Modeling: Use the COVID-19, flu, and NSSP columns as features
            and learn cross-correlations to inform RSV forecasts.



G. Candidate Model Inventories

Supplementary Table 13 | Inventory of all ERA influenza candidate models evaluated during model
selection for the 2025–26 season (one row per ERA run). Validation and Test are ERA ’s internal
held-out selection scores on the periods illustrated in Fig. 1; the selection score = validation + 2×
test (lower is better), and the three score columns are shaded independently green (best) to red
(worst). Models are ranked by ascending selection score. Models prefixed by * were included in
Google_SAI-FluEns submitted to FluSight; ✓ in the GoogleHub column marks models recorded on
the Google Research GitHub.

                                                                                             Selection
 Model                                           Type           Validation       Test                     GoogleHub
                                                                                               score
 *G-LANL_DBM x UMass_Flusion               Recombination           59.3          42.1          143.5         ✓
 *G-LANL_DBM x LANL_Inferno                Recombination           63.1          42.2          147.5         ✓
 *G-CU_SIRS x UVA_Gaussian_
                                           Recombination           59.9          45.4          150.7         ✓
 processes
 G-LANL_DBM x UGuelph_
                                           Recombination           60.2          46.0          152.2
 CompositeCurve
 *G-NU-PGF_FLUH [G3Pro pkg                     Scientist-
                                                                   61.1          45.8          152.7         ✓
 n2027]                                        inspired
                                               Scientist-
 *G-NU-PGF_FLUH [G3 es n838]                                       64.8          44.7          154.2         ✓
                                               inspired
 *G-Cornell_JHU-hierarchSIR [run               Scientist-
                                                                   72.5          41.0          154.5         ✓
 1]                                            inspired
                                               Scientist-
 *G-UGA_flucast-INFLAenza                                          51.4          51.8          155.0         ✓
                                               inspired
 G-CFA_Pyrenew_Pyrenew_H_Flu x
                                           Recombination           64.5          46.0          156.5
 UMass_Flusion
 G-CU_SIRS x UGuelph_
                                           Recombination           58.3          49.8          157.9
 CompositeCurve
 G-CMU_climate_baseline x LANL_
                                           Recombination           61.6          48.9          159.4
 DBM
 G-CU_SIRS x UMass-gbqr                    Recombination           65.7          48.3          162.3
 G-CFA_Pyrenew_Pyrenew_H_Flu x
                                           Recombination           55.9          53.9          163.7
 CMU_climate_baseline
 *G-CMU_climate_baseline x UGA_
                                           Recombination           62.0          50.9          163.8         ✓
 flucast_Copycat
                                               Scientist-
 *G-PSI-PROF_MOA [run 1]                                           69.9          47.2          164.3         ✓
                                               inspired



                                                                                                                  51

## Page 52

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                                                                           Selection
Model                                          Type           Validation       Test                     GoogleHub
                                                                                             score
G-Two_Stage_Classifier_
                                              AI-led             69.1          47.9          164.9
Regression
                                             Scientist-
*G-UMass_Flusion                                                 60.3          52.6          165.5         ✓
                                             inspired
*G-CU_SIRS x CMU_climate_
                                         Recombination           63.9          50.9          165.7         ✓
baseline
G-CMU_climate_baseline x CU_
                                         Recombination           56.6          54.6          165.8
SIRS
*G-multi-layer-SE                             AI-led             60.7          52.6          165.9         ✓
G-CU_SIRS x UMass_KCDE                   Recombination           60.6          53.4          167.4
G-CU_SIRS x UGA_flucast-
                                         Recombination           54.1          57.5          169.1
INFLAenza
G-PSI_PROF x UVA_Gaussian_
                                         Recombination           68.4          50.4          169.2
processes
G-LANL_DBM [G3Flash pkg n717]                 AI-led             73.4          48.5          170.4         ✓
                                             Scientist-
G-NU-PGF_FLUH [pkg]                                              74.7          48.0          170.7
                                             inspired
                                             Scientist-
G-UMass-gbqr                                                     67.8          51.5          170.8         ✓
                                             inspired
G-CU_SIRS x UGA_flucast_Copycat          Recombination           54.4          58.3          171.0
G-CU_SIRS x UMass_Flusion                Recombination           63.5          53.8          171.1
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                         Recombination           58.3          56.7          171.7
UMass_KCDE
G-PSI_PROF x CMU_climate_
                                         Recombination           44.7          63.7          172.1
baseline
G-CMU_climate_baseline x CFA_
                                         Recombination           63.5          54.4          172.3
Pyrenew_Pyrenew_H_Flu
                                             Scientist-
G-CU_SIRS                                                        56.6          58.6          173.8         ✓
                                             inspired
G-CMU_climate_baseline x UMass-
                                         Recombination           56.8          58.6          174.0
ar6_pooled
G-LANL_DBM x CMU_timeseries              Recombination           60.3          57.0          174.3
G-Cornell_JHU-hierarchSIR                    Scientist-
                                                                 73.2          50.9          175.0         ✓
[G3Flash pkg n2211]                          inspired
G-LANL_DBM x UGA_flucast_
                                         Recombination           65.3          55.2          175.7
Copycat
G-CMU_climate_baseline x UVA_
                                         Recombination           63.4          56.3          176.0
Gaussian_processes
                                             Scientist-
G-UGA_flucast_Copycat                                            69.1          53.9          176.9         ✓
                                             inspired
                                             Scientist-
G-NU-PGF_FLUH [run 1]                                            78.4          49.5          177.4         ✓
                                             inspired
                                             Scientist-
G-CMU_timeseries                                                 65.9          55.8          177.5         ✓
                                             inspired


                                                                                                                52

## Page 53

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                                                                           Selection
Model                                          Type           Validation       Test                     GoogleHub
                                                                                             score
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                         Recombination           64.3          57.3          178.9
UGuelph_CompositeCurve
G-PSI_PROF x UMass-gbqr                  Recombination           67.9          55.9          179.7
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                         Recombination           62.4          58.7          179.8
UGA_flucast_Copycat
G-DGP-SAD                                     AI-led             76.2          52.0          180.2
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                         Recombination           77.0          51.6          180.2
LANL_Inferno
G-PSI_PROF x UGA_flucast_
                                         Recombination           63.5          58.9          181.3
Copycat
G-PSI_PROF x UGuelph_
                                         Recombination           75.0          53.4          181.8
CompositeCurve
G-Time_Series_to_Vision_
                                              AI-led             63.5          59.3          182.0         ✓
Transfer_Learning
G-CMU_climate_baseline x UMass_
                                         Recombination           58.7          61.9          182.5
KCDE
G-CU_SIRS x UMass-ar6_pooled             Recombination           53.7          64.4          182.5
G-NU-PGF_FLUH [G3Flash pkg                   Scientist-
                                                                 76.8          53.5          183.8         ✓
n321]                                        inspired
                                             Scientist-
G-UMass-ar6_pooled                                               70.6          57.3          185.2         ✓
                                             inspired
G-CMU_climate_baseline x
                                         Recombination           73.8          55.8          185.4         ✓
UGuelph_CompositeCurve
G-LANL_DBM x UMass_KCDE                  Recombination           49.7          67.9          185.5
G-PSI_PROF x UMass_KCDE                  Recombination           58.4          63.7          185.8
G-Cornell_JHU-hierarchSIR                    Scientist-
                                                                 79.0          53.4          185.8         ✓
[G3Pro pkg]                                  inspired
                                             Scientist-
G-CFA_Pyrenew_Pyrenew_H_Flu                                      73.9          56.0          185.9         ✓
                                             inspired
G-AETF                                        AI-led             67.7          60.3          188.3
G-CMU_climate_baseline x PSI_
                                         Recombination           61.6          63.4          188.4
PROF
G-LANL_DBM x UVA_Gaussian_
                                         Recombination           60.6          63.9          188.4
processes
                                             Scientist-
G-Cornell_JHU-hierarchSIR [G3]                                   72.7          57.9          188.5         ✓
                                             inspired
                                             Scientist-
G-LANL_DBM [run 1]                                               63.2          63.0          189.2
                                             inspired
G-unconstrained search                        AI-led             65.3          62.2          189.7         ✓
G-PSI_PROF x LANL_Inferno                Recombination           74.4          58.1          190.6
G-LANL_DBM x UMass-gbqr                  Recombination           62.7          64.0          190.7
G-epi-bridge                                  AI-led             81.2          54.9          191.0




                                                                                                                53

## Page 54

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                                                                             Selection
Model                                            Type           Validation       Test                     GoogleHub
                                                                                               score
G-CMU_climate_baseline x UMass-
                                           Recombination           68.3          61.4          191.1
gbqr
                                               Scientist-
G-NU-PGF_FLUH [G3]                                                 53.4          68.9          191.2
                                               inspired
G-CMU_climate_baseline x LANL_
                                           Recombination           69.7          61.1          191.9
Inferno
G-CU_SIRS x CMU_timeseries                 Recombination           67.1          62.7          192.5
G-LANL_DBM x CMU_climate_
                                           Recombination           61.8          66.4          194.6
baseline
G-neuro-mech-QSE                                AI-led             73.4          61.7          196.8
                                               Scientist-
G-PSI_PROF                                                         84.8          56.3          197.4         ✓
                                               inspired
                                               Scientist-
G-Cornell_JHU-hierarchSIR [pkg]                                    86.3          56.3          198.9
                                               inspired
                                               Scientist-
G-NU-PGF_FLUH [run 2]                                              68.5          65.5          199.5
                                               inspired
                                               Scientist-
G-UGuelph_CompositeCurve                                           81.3          59.7          200.7         ✓
                                               inspired
G-PSI_PROF x UMass-ar6_pooled              Recombination           55.5          72.7          200.9
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                           Recombination           47.7          76.8          201.3
UMass-ar6_pooled
G-PI-GTN                                        AI-led             86.9          64.1          215.1
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                           Recombination           86.4          64.6          215.6
CMU_timeseries
G-EpiSERA                                       AI-led             81.4          68.0          217.4
                                               Scientist-
G-UVA_Gaussian_processes                                           80.3          69.6          219.5         ✓
                                               inspired
                                               Scientist-
G-LANL_Inferno                                                     64.5          78.2          220.9
                                               inspired
G-DERAS                                         AI-led             78.2          72.3          222.8
                                               Scientist-
G-UMass_KCDE                                                       80.5          72.0          224.5         ✓
                                               inspired
G-LANL_DBM x UMass-ar6_pooled              Recombination           64.0          83.3          230.6
                                               Scientist-
G-CMU_climate_baseline                                             89.4          79.1          247.6         ✓
                                               inspired
G-CFA_Pyrenew_Pyrenew_H_Flu x
                                           Recombination           47.3         102.4          252.1
UGA_flucast-INFLAenza
                                               Scientist-
G-LANL_DBM [G3]                                                   120.0          75.6          271.2         ✓
                                               inspired
G-PSI_PROF x CMU_timeseries                Recombination          102.5          86.0          274.5
G-ASST-Flu                                      AI-led            176.1          91.4          358.9
G-PSI_PROF x UGA_flucast-
                                           Recombination           55.4         161.0          377.4
INFLAenza


                                                                                                                  54

## Page 55

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                                                                              Selection
 Model                                            Type           Validation       Test                     GoogleHub
                                                                                                score
                                                Scientist-
 G-PSI-PROF_MOA [run 2]                                            129.9         148.6          427.1         ✓
                                                inspired
                                                Scientist-
 G-LANL_DBM [pkg]                                                  224.3         128.3          480.9
                                                inspired
 G-CFA_Pyrenew_Pyrenew_H_Flu x
                                            Recombination           61.2         232.4          526.0
 UVA_Gaussian_processes
 G-GEPLABS                                       AI-led            252.6         137.2          527.0
 G-CMU_climate_baseline x UGA_
                                            Recombination           53.4         264.4          582.2
 flucast-INFLAenza
 G-CU_SIRS x LANL_Inferno                   Recombination           55.2       15,128.0       30,311.2



Supplementary Table 14 | Inventory of all ERA COVID-19 candidate models evaluated during model
selection for the 2025–26 season (one row per ERA run). Validation and Test are ERA ’s internal
held-out selection scores on the periods illustrated in Fig. 1; the the selection score = validation
+ 2× test (lower is better), and the three score columns are shaded independently green (best) to
red (worst). Models are ranked by ascending selection score. Models prefixed by * were included in
Google_SAI-Ensemble submitted to COVIDHub; ✓ in the GoogleHub column marks models recorded
on the Google Research GitHub.

                                                                                              Selection
 Model                                            Type           Validation       Test                     GoogleHub
                                                                                                score
                                                Scientist-
 *G-UM-DeepOutbreak                                                 34.5          26.2           86.9         ✓
                                                inspired
                                                Scientist-
 *G-MOBS-GLEAM_COVID                                                35.1          27.8           90.7         ✓
                                                inspired
 *G-DeepResearch_
                                                 AI-led             35.9          27.9           91.7         ✓
 CounterfactualSimulation
                                                Scientist-
 *G-NEU_ISI-AdaptiveEnsemble                                        39.1          26.7           92.5         ✓
                                                inspired
                                                Scientist-
 *G-UMass-gbqr                                                      36.3          28.3           92.9         ✓
                                                inspired
                                                Scientist-
 G-OHT_JHU-nbxd                                                     35.8          28.8           93.4
                                                inspired
 *G-CMU_TimeSeries-UMass_gbqr               Recombination           37.9          28.0           93.9         ✓
                                                Scientist-
 *G-CADPH-CovidCAT_Ensemble                                         41.3          27.0           95.3         ✓
                                                inspired
 *G-DeepResearch_
                                                 AI-led             38.4          29.3           97.0         ✓
 RegimeSwitchingDetection
 *G-CEPH_Rtrend_covid-CMU_
                                            Recombination           37.4          30.2           97.8         ✓
 climate_baseline
 *G-CMU_climate_baseline-UMass_
                                            Recombination           41.1          29.4           99.9         ✓
 ar6_pooled
                                                Scientist-
 G-UMass-ar6_pooled                                                 41.1          30.5          102.1         ✓
                                                inspired


                                                                                                                   55

## Page 56

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                                                                              Selection
 Model                                            Type           Validation       Test                     GoogleHub
                                                                                                score
                                                Scientist-
 G-CFA-EpiAutoGP                                                    43.4          30.3          104.0         ✓
                                                inspired
                                                Scientist-
 G-Metaculus-cp                                                     42.0          31.1          104.2         ✓
                                                inspired
                                                Scientist-
 G-UGA_flucast-INFLAenza                                            55.1          30.9          116.9         ✓
                                                inspired
                                                Scientist-
 G-CMU-TimeSeries                                                   55.7          30.8          117.3         ✓
                                                inspired
                                                Scientist-
 G-JHU_CSSE-CSSE_Ensemble                                           52.6          37.6          127.8         ✓
                                                inspired
                                                Scientist-
 G-CMU-climate_baseline                                             61.1          44.3          149.7         ✓
                                                inspired
                                                Scientist-
 G-CEPH-Rtrend_covid                                                50.2         116.7          283.6         ✓
                                                inspired



Supplementary Table 15 | Inventory of all ERA RSV candidate models evaluated during model
selection for the 2025–26 season (one row per ERA run). Validation and Test are ERA ’s internal
held-out selection scores on the periods illustrated in Fig. 1; the the selection score = validation
+ 2× test (lower is better), and the three score columns are shaded independently green (best) to
red (worst). Models are ranked by ascending selection score. Models prefixed by * were included in
Google_SAI-RSVEns submitted to RSVHub; ✓ in the GoogleHub column marks models recorded on
the Google Research GitHub.

                                                                                              Selection
 Model                                            Type           Validation       Test                     GoogleHub
                                                                                                score
 *G-general_instruction_2                        AI-led             21.7           3.2           28.1         ✓
 *G-general_instruction_lgbm                     AI-led             23.2           2.5           28.2         ✓
 G-updated general instruction                   AI-led             24.9           3.1           31.1
 G-adversarial_domain_adapt                      AI-led             23.0           4.6           32.2
                                                Scientist-
 G-CFA_Pyrenew-Pyrenew_E_RSV                                        27.5           3.3           34.1
                                                inspired
                                                Scientist-
 G-UGA_flucast-INFLAenza                                            27.4           3.5           34.4
                                                inspired
                                                Scientist-
 G-CFA_Pyrenew-Pyrenew_HE_RSV                                       27.6           3.6           34.8
                                                inspired
 G-bsts_nowcasting                               AI-led             28.5           3.2           34.9
 G-multitask_shared_encoder                      AI-led             25.5           8.0           41.5
                                                Scientist-
 G-UM-DeepOutbreak                                                  36.1           9.3           54.7
                                                inspired
 G-bayesian_transfer_priors                      AI-led             57.6           8.9           75.4
                                                Scientist-
 G-CEPH-Rtrend_rsv                                                  48.5          15.4           79.3
                                                inspired
 G-nhits_hierarchical_interp                     AI-led             65.9          20.6          107.1


                                                                                                                   56

## Page 57

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



                                                                                             Selection
 Model                                           Type           Validation       Test                     GoogleHub
                                                                                               score
                                               Scientist-
 G-CFA_Pyrenew-Pyrenew_H_RSV                                       94.1          10.3          114.7
                                               inspired
 G-hybrid_mechanistic_ude                       AI-led             94.1          10.4          114.9
 G-deepar_cold_start                            AI-led             94.1          10.4          114.9



References
 [1] Viboud, C. et al. The RAPIDD Ebola forecasting challenge: Synthesis and lessons learnt. Epidemics
     22, 13–21 (2018).

 [2] Del Valle, S. Y. et al. Summary results of the 2014-2015 DARPA Chikungunya challenge. BMC
     Infectious Diseases 18, 245 (2018). URL https://doi.org/10.1186/s12879-018-3124-7.

 [3] Johansson, M. A. et al. An open challenge to advance probabilistic forecasting for
     dengue epidemics. Proceedings of the National Academy of Sciences 116, 24268–24274
     (2019). URL https://www.pnas.org/doi/abs/10.1073/pnas.1909865116. https://www.pnas.
     org/doi/pdf/10.1073/pnas.1909865116.

 [4] Lutz, C. S. et al. Applying infectious disease forecasting to public health: a path forward using
     influenza forecasting examples. BMC Public Health 19, 1659 (2019). URL https://doi.org/
     10.1186/s12889-019-7966-8.

 [5] Shea, K. et al. Harnessing multiple models for outbreak management. Science 368, 577–579
     (2020). URL https://www.science.org/doi/abs/10.1126/science.abb9934.

 [6] Reich, N. G. et al. Collaborative hubs: Making the most of predictive epidemic modeling.
     American Journal of Public Health 112, 839–842 (2022). URL https://ajph.aphapublications.
     org/doi/full/10.2105/AJPH.2022.306831.

 [7] Mellor, J. et al. Forecasting COVID-19, influenza, and RSV hospitalizations over winter 2023–4
     in England. International Journal of Epidemiology 54 (2025). URL https://doi.org/10.1093/
     ije/dyaf066.

 [8] Kerr, M. et al. A software platform for collaborative infectious disease modelling. Nature Health
     1, 1141–1150 (2026). URL https://www.nature.com/articles/s44360-026-00145-7.

 [9] Centers for Disease Control and Prevention. FluSight: Influenza forecasting. https://www.cdc.
     gov/flu-forecasting/about/flusight.html (2024). GitHub: https://github.com/cdcepi/
     FluSight-forecast-hub.

[10] Cramer, E. Y. et al. The United States COVID-19 Forecast Hub dataset. Scientific Data 9, 462
     (2022).

[11] Centers for Disease Control and Prevention. RSV Forecast Hub. https://github.com/CDCgov/
     rsv-forecast-hub (2024).

[12] McGowan, C. J. et al. Collaborative efforts to forecast seasonal influenza in the United
     States, 2015–2016. Scientific Reports 9, 683 (2019). URL https://www.nature.com/articles/
     s41598-018-36361-9.


                                                                                                                  57

## Page 58

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



[13] Reich, N. G. et al. A collaborative multiyear, multimodel assessment of seasonal influenza
     forecasting in the United States. Proceedings of the National Academy of Sciences 116, 3146–3154
     (2019). URL https://www.pnas.org/doi/full/10.1073/pnas.1812594116.
[14] Cramer, E. Y. et al. Evaluation of individual and ensemble probabilistic forecasts of COVID-19
     mortality in the United States. Proceedings of the National Academy of Sciences 119, e2113561119
     (2022). URL https://www.pnas.org/doi/10.1073/pnas.2113561119.
[15] Paireau, J. et al. An ensemble model based on early predictors to forecast COVID-19 health care
     demand in France. Proceedings of the National Academy of Sciences 119, e2103302119 (2022).
     URL https://www.pnas.org/doi/abs/10.1073/pnas.2103302119.
[16] Sherratt, K. et al. Predictive performance of multi-model ensemble forecasts of COVID-19 across
     European nations. eLife 12, e81916 (2023).
[17] Mathis, S. M. et al. Evaluation of FluSight influenza forecasting in the 2021–22 and 2022–23 sea-
     sons with a new target laboratory-confirmed influenza hospitalizations. Nature Communications
     15, 6289 (2024). URL https://www.nature.com/articles/s41467-024-50601-9.
[18] Reich, N. G. et al. Accuracy of real-time multi-model ensemble forecasts for seasonal influenza
     in the U.S. PLOS Computational Biology 15, e1007486 (2019). URL https://journals.plos.
     org/ploscompbiol/article?id=10.1371/journal.pcbi.1007486.
[19] Lopez, V. K. et al. Challenges of COVID-19 case forecasting in the US, 2020–2021. PLOS
     Computational Biology 20, e1011200 (2024). URL https://journals.plos.org/ploscompbiol/
     article?id=10.1371/journal.pcbi.1011200.
[20] Aygün, E. et al. An AI system to help scientists write expert-level empirical software. Nature
     654, 909–916 (2026).
[21] Silver, D. et al. Mastering the game of Go without human knowledge. Nature 550, 354–359
     (2017).
[22] Centers for Disease Control and Prevention. FluSight 2025–2026 Evaluation (2026). URL
     https://www.cdc.gov/flu-forecasting/evaluation/2025-2026-report.html.
[23] Bracher, J., Ray, E. L., Gneiting, T. & Reich, N. G. Evaluating epidemic forecasts in an interval
     format. PLOS Computational Biology 17, e1008618 (2021).
[24] Bosse, N. I. et al. Scoring epidemiological forecasts on transformed scales. PLOS Compu-
     tational Biology 19, e1011393 (2023). URL https://www.ncbi.nlm.nih.gov/pmc/articles/
     PMC10495027/.
[25] Bosse, N. I. et al. Evaluating forecasts with scoringutils in r. arXiv preprint arXiv:2205.07090
     (2022). URL https://arxiv.org/abs/2205.07090.
[26] Gneiting, T. & Raftery, A. E. Strictly proper scoring rules, prediction, and estimation. Journal of
     the American Statistical Association 102, 359–378 (2007).
[27] Ray, E. L., Wang, Y., Wolfinger, R. D. & Reich, N. G. Flusion: Integrating multiple data sources
     for accurate influenza predictions. arXiv preprint arXiv:2407.19054 (2024). URL https:
     //arxiv.org/abs/2407.19054.
[28] Fox, S. J., Case, B. & Salcedo, M. UGA_flucast-INFLAenza: A spatial time-series influenza
     forecasting model. URL https://thefoxlab.wordpress.com/. Forecasting model submitted to
     the CDC FluSight Forecast Hub.

                                                                                                          58

## Page 59

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



[29] Alleman, T. W. et al. Data assimilation substitutes for biological complexity in hybrid influenza
     forecasting models. medRxiv (2026). URL https://doi.org/10.64898/2026.05.19.26353597.
     Preprint, Version 2.

[30] St-Onge, G., Boudreau, M., Johansson, M. & Lopez, D. PGF_FLUH: Pgf influenza forecasting
     model. URL https://github.com/dimitri-lopez/FluSight-forecast-hub. Forecasting model
     submitted to the CDC FluSight Forecast Hub.

[31] He, X., Zhao, K. & Chu, X. AutoML: A survey of the state-of-the-art. Knowledge-Based Systems
     212, 106622 (2021).

[32] Bilinski, A. M., Salomon, J. A. & Hatfield, L. A. Adaptive metrics for an evolving pandemic:
     A dynamic approach to area-level COVID-19 risk designations. Proceedings of the National
     Academy of Sciences 120, e2302528120 (2023). URL https://www.pnas.org/doi/10.1073/
     pnas.2302528120.

[33] Gerding, A., Reich, N. G., Rogers, B. & Ray, E. L. Evaluating infectious disease forecasts with
     allocation scoring rules. Journal of the Royal Statistical Society Series A: Statistics in Society 188,
     1299–1325 (2025). URL https://doi.org/10.1093/jrsssa/qnae136.

[34] Mills, C. et al. From metric to action: The decision value of infectious disease forecasts (2026).
     URL https://www.medrxiv.org/content/10.1101/2025.07.20.25331802v2.

[35] Claeskens, G., Magnus, J. R., Vasnev, A. L. & Wang, W. The forecast combination puzzle: A
     simple theoretical explanation. International Journal of Forecasting 32, 754–762 (2016). URL
     https://www.sciencedirect.com/science/article/pii/S0169207016000327.

[36] Ray, E. L. et al. Comparing trained and untrained probabilistic ensemble forecasts of COVID-19
     cases and deaths in the United States. International Journal of Forecasting 39, 1366–1383
     (2023). URL https://www.sciencedirect.com/science/article/pii/S0169207022000966.

[37] Google Cloud. Gemini 2.5 flash. Google Cloud Documentation (2026). URL https://docs.
     cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.       Ac-
     cessed: 2026-10-13.

[38] Centers for Disease Control and Prevention. Weekly hospital respiratory data (HRD) metrics by
     jurisdiction, National Healthcare Safety Network (NHSN) (2025). URL https://data.cdc.gov/
     Public-Health-Surveillance/Weekly-Hospital-Respiratory-Data-HRD-Metrics-by-Ju/
     mpgq-jmmr.

[39] Centers for Disease Control and Prevention. U.S. Outpatient Influenza-like Illness Surveillance
     Network (ILINet) Data (2026). URL https://cdc.gov.

[40] Zanetta, F. & Allen, S. scoringrules: a python library for probabilistic forecast evaluation (2024).
     URL https://github.com/frazane/scoringrules.

[41] Pollett, S. et al. Recommended reporting items for epidemic forecasting and prediction research:
     The EPIFORGE 2020 guidelines. PLOS Medicine 18, e1003793 (2021).




                                                                                                           59

## Page 60

Prospective multi-pathogen disease forecasting using autonomous LLM-guided tree search



Acknowledgements
We are grateful to our colleagues in Google Research and Google DeepMind for the environment
in which to do this work. We are grateful for our coauthors in the original ERA paper 20 , and in
particular would like to thank Matthew Abraham, Erica Brand, Marc Coram, Lizzie Dorfman for help
and important discussions, as well as John Platt, Yossi Matias and James Manyika for their support
and encouragement.


Author Contributions
S.M. and Z.S. designed the study, executed the ERA forecasting pipelines, and conducted the primary
data analysis. M.P. developed and analyzed the LLM judge mechanisms and instruction-following
criteria. N.G.R. provided domain-specific epidemiological expertise, guided the selection of reference
models, and validated method fidelity. B.P.W. provided strategic direction on the ERA architecture.
M.P.B. directed and advised on the overall project. All authors contributed to the writing and editing
of the manuscript.


Competing Interests
S.M. carried out this work as part of a student researchership at Google Research. M.P.B. holds
appointments at both Harvard University and Google Research. M.P. is an employee of Google
DeepMind. B.P.W. and Z.S. are employees of Google Research. N.G.R. serves as a faculty member at
the University of Massachusetts Amherst and was paid as a scientific consultant by Google to provide
expertise for and advice on the experiments presented in this paper. His effort on this project was
supported by Google, and aligned with UMass policies on external consulting. His engagement with
Google was disclosed to and approved by the UMass Research Compliance office.




                                                                                                          60
