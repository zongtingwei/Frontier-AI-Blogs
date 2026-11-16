# Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning

Source: https://arxiv.org/pdf/2510.18318

## Page 1

2026-02-19



                                         Earth AI: Unlocking Geospatial Insights with
                                         Foundation Models and Cross-Modal
                                         Reasoning
                                         Aaron Bell*,1 , Amit Aides*,1 , Amr Helmy*,1 , Arbaaz Muslim*,1 , Aviad Barzilai*,1 , Aviv Slobodkin*,1 , Bolous
                                         Jaber*,1 , David Schottlander*,1 , George Leifman*,1 , Joydeep Paul*,1 , Mimi Sun*,1 , Nadav Sherman*,1 , Natalie
                                         Williams*,1 , Per Bjornsson*,1 , Roy Lee*,1 , Ruth Alcantara*,1 , Thomas Turnbull*,1 , Tomer Shekel*,1 , Vered
                                         Silverman*,6 , Yotam Gigi*,1 , Adam Boulanger1 , Alex Ottenwess1 , Ali Ahmadalipour2 , Anna Carter1 , Behzad
                                         Vahedi2 , Charles Elliott3 , David Andre2 , Elad Aharoni1 , Gia Jung1 , Hassler Thurston3 , Jacob Bien1 , Jamie
                                         McPike1 , Jessica Sapick1 , Juliet Rothenberg1 , Kartik Hegde1 , Kel Markert3 , Kim Philipp Jablonski1 , Luc
                                         Houriez2 , Monica Bharel1 , Phing VanLee1 , Reuven Sayag1 , Sebastian Pilarski1 , Shelley Cazares5 , Shlomi




arXiv:2510.18318v4 [cs.AI] 18 Feb 2026
                                         Pasternak1 , Siduo Jiang3 , Thomas Colthurst1 , Yang Chen3 , Yehonathan Refael1 , Yochai Blau1 , Yuval Carny1 ,
                                         Yael Maguire4 , Avinatan Hassidim1 , James Manyika1 , Tim Thelin†,1 , Genady Beryozkin†,1 , Gautam Prasad†,1 ,
                                         Luke Barrington†,1 , Yossi Matias†,1 , Niv Efron†,1 and Shravya Shetty†,1
                                         * Core contributor listed alphabetically, † Co-last author, 1 Google Research, 2 Google X, 3 Google Cloud, 4 Google Geo, 5 Google Public

                                         Sector, 6 Work done at Google via Qualitest



                                         Geospatial data offers immense potential for understanding our planet. However, the sheer volume and
                                         diversity of this data along with its varied resolutions, timescales, and sparsity pose significant challenges
                                         for thorough analysis and interpretation. This paper introduces Earth AI, a family of geospatial AI models
                                         and agentic reasoning that enables significant advances in our ability to unlock novel and profound
                                         insights into our planet. This approach is built upon foundation models across three key domains—
                                         Planet-scale Imagery, Population, and Environment—and an intelligent Gemini-powered reasoning
                                         engine. We present rigorous benchmarks showcasing the power and novel capabilities of our foundation
                                         models and validate that when used together, they provide complementary value for geospatial inference
                                         and their synergies unlock superior predictive capabilities. To handle complex, multi-step queries, we
                                         developed a Gemini-powered agent that jointly reasons over our multiple foundation models along with
                                         large geospatial data sources and tools. On a new benchmark of real-world crisis scenarios, our agent
                                         demonstrates the ability to deliver critical and timely insights, effectively bridging the gap between raw
                                         geospatial data and actionable understanding.


                                         1. Introduction
                                         Understanding signals from our planet and reasoning about their effect on our livelihoods has inspired
                                         human curiosity and innovation for millennia, from the earliest origins of folklore as a guide to natural
                                         wisdom, to the first applications of computer science for weather forecasting (Lynch, 2008).
                                             Decades of siloed geospatial data from satellites (Donlon et al., 2012; Drusch et al., 2012), sensors
                                         (Gorelick et al., 2017; Hersbach et al., 2020; Muñoz-Sabater et al., 2021), and demographic records
                                         (Data Commons, 2025a,b) have posed a significant challenge to cross-domain analysis. To address
                                         this, the field of Geospatial AI (GeoAI) (Iyer et al., 2025) has evolved from specialized models to
                                         general-purpose Foundation Models for Earth Observation (Zhu et al., 2024). This shift, driven by
                                         large-scale datasets (Jakubik et al., 2023; Wang et al., 2023) and benchmarks (Mai et al., 2024),
                                         has culminated in agentic systems where Large Language Models (LLMs) reason over geospatial
                                         data, tested by new frameworks (Kao et al., 2025) and reasoning benchmarks (Dihan et al., 2025;
                                         Yerramilli et al., 2025).


                                         Corresponding author(s): {shekelto, sshetty}@google.com
                                         © 2026 Google. All rights reserved

## Page 2

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



    Our work builds on these foundations to propose a new paradigm for planetary analysis. We
introduce “Earth AI”, an interoperable family of geospatial AI models orchestrated by a customizable
geospatial reasoning agent to create a holistic, multi-modal view of the Earth. Using Foundation
Models (FMs) and LLM based reasoning, we build generalizable systems that surpass the limitations
of single-purpose models and are capable of generating novel and actionable insights across a wide
spectrum of planetary questions (see Figure 1 for an overview).
   Our approach leverages three categories of Earth data: Imagery, Population and Environment. For
each category, we developed novel, foundation Earth AI Models that demonstrate state of the art
performance in benchmark tasks.
    Imagery incorporates satellite, aerial and ground level imagery, sensor observations and related
models (Gorelick et al., 2017) of the planet, including mapping of urban and agricultural landscapes
(Dua et al., 2024; Goroshin et al., 2023; Sirko et al., 2021, 2024), classifying global land cover
(Brown et al., 2022), discovering temporal urban patterns (Deng et al., 2025), producing multi-source
compact embeddings (Brown et al., 2025) and the Remote Sensing Foundations vision backbones
and multimodal models.
    Population encompasses observation and analysis of humans and their impact on the earth, in-
cluding maps and data about the built environment (Weiss et al., 2020), simulation and optimization
of mobility patterns and transportation systems (e.g., traffic, migration) (Aktay et al., 2020; Choud-
hury et al., 2024; Cook et al., 2025; Haddad et al., 2024; Zhang et al., 2024a), demographic and
socioeconomic patterns (Data Commons, 2025a) public health and vectors of disease transmission
(Wellenius et al., 2021) and our Population Dynamics Foundations integrating human behavior and
location (Agarwal et al., 2024).
    Environment relates to spatiotemporal signals capturing dynamics of the Earth, including observa-
tions and models of weather, air quality, and climate (Agrawal et al., 2025; Google, 2025b,e; Kochkov
et al., 2024; Lam et al., 2023; Price et al., 2025), forecasts and tracking of natural disasters, such as
cyclones (Alet et al., 2025), floods (Nearing et al., 2024), and wildfires (Matias, 2021), and maps of
habitat loss and its underlying drivers (Sims et al., 2023).
    To address real-world, multimodal challenges, we orchestrate these individual Earth AI Models
with a Gemini-powered Geospatial Reasoning agent. By uniting natural language interactions and
model connectivity across multiple domains that are usually analyzed separately, we expand the
ability for non-expert users to analyze important questions without needing to download intermediate
elements of answers and join or cross-reference results manually. This paradigm greatly expands the
range of users to include anyone who can formulate a well-structured question and assess the resulting
response. In this way, Earth AI allows for holistic, multi-faceted analysis and insight generation at
a scale that was previously intractable. We demonstrate the power of this approach using a new
benchmark of complex, real-world crisis response scenarios, showing how the synthesis of diverse
data sources can unlock critical and time-sensitive insights.




                                                                                                           2

## Page 3

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning
 10/17/25, 3:00 PM                                                  Photo note




Figure 1 | EarthAI Overview: Earth AI builds on diverse geospatial data and tools across many sources
and modalities (left) that are processed by specialized sub-agents and models spanning Imagery,
Population, and Environment (middle). The Earth AI geospatial reasoning agent (right) ties these
together              to enable comprehensive geospatial analysis and insight generation.
  https://keep.google.com/u/0/#NOTE/1JQ-HMNIHSAxEJHmGDFw4q1sxihp__8SVAdCbupe5UMdqK9lQF6lLYUIaHGeVeg 1/1




      The key findings from our evaluation of the Earth AI approach are summarized below:

     • State-of-the-Art Earth AI Models: We demonstrate that our Remote Sensing Foundations
       achieve state-of-the-art (SOTA) performance on tasks such as open-vocabulary object detection
       and zero-shot cross-modal retrieval. Concurrently, our Population Dynamics Foundations has
       been independently validated to improve real-world retail and public health applications, and
       has been extended to provide temporal embeddings at a monthly granularity.
     • Leading-edge Predictive Power Through Model Synergy: We provide strong evidence that
       the integration of models from different modalities yields superior predictive capabilities. By
       combining signals from our Imagery, Population and Environment models and datasets, we
       achieve higher predictive accuracy on real-world classification and forecasting tasks versus a
       single modality analysis.
     • Complex Problem-Solving via Agentic Reasoning: We show that the Gemini-powered rea-
       soning agent can effectively deconstruct complex geospatial queries, select the appropriate
       models and tools in sequence, present transparent reasoning, and synthesize results into a
       coherent answer, demonstrating a robust capability to automate and scale complex analysis and
       insight generation across a number of domains, for example, identifying geographic regions
       with elevated short-term flood risk and high social vulnerability.


2. Earth AI Capabilities
We summarize the capabilities of Earth AI in this section. First, we introduce the core foundation
Earth AI Models trained on specialized geospatial datasets. Next, we demonstrate how these models
can be combined to create powerful predictive applications by leveraging their synergistic strengths.
Finally, we describe an approach to orchestrating all of these components to solve complex, multi-step
queries using agentic Geospatial Reasoning.

                                                                                                                3

## Page 4

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



2.1. Earth AI Models

Our core Earth AI models are trained on specialized geospatial datasets across three categories of
Earth data to analyze distinct aspects of our planet. First, we introduce our Imagery models, trained
on remote sensing datasets. Next, we describe our Population model, which captures the dynamics
of human behavior in relation to geography. Finally, we detail our suite of Environment models for
weather, climate, and natural crisis applications.

2.1.1. Imagery: Remote Sensing Foundations

Existing generalist geospatial capabilities were built through large-scale pre-training on multispectral
satellite imagery (Jakubik et al., 2023) while specialized architectures like SatMAE utilize masked
autoencoding for downstream tasks (Cong et al., 2022). Our Remote Sensing (RS) Foundation models
(Figure 2) address key challenges in Earth observation—such as limited labeled datasets and unique
image distributions—to unlock new capabilities in visual understanding. These models provide a
roadmap toward scalable, general-purpose RS analysis, bridging the gap between advancements in
general computer vision and the specific demands of geospatial data.
   This family of models features three core capabilities:

   • Vision-Language Understanding: We showcase vision-language models (VLMs) that connect
     remote sensing imagery with natural language. These models learn to map both visual and
     textual inputs into a joint embedding space, a process that enables the quantification of se-
     mantic similarity between an image and a corresponding text description. This core capability
     enables the model to perform dynamic, zero-shot image classification and retrieval using natural
     language prompts, effectively handling labels or descriptions not seen during its training.
   • Open-Vocabulary Object Detection: We further present an open-vocabulary object detection
     (OVD) model that leverages VLM-derived embeddings. This allows the model to detect previously
     unseen object categories in a zero-shot setting, thus supporting detailed queries over satellite
     and aerial imagery. A Few-shot algorithm can further improve performance using just tens of
     annotated examples.
   • General-Purpose Vision-Transformer (ViT) Backbone: We also feature a comprehensive
     method for pre-training a vision-transformer encoder on a combination of large-scale, unlabeled
     remote sensing imagery and smaller-scale labeled datasets. The resulting model was rigorously
     evaluated across scene classification, object detection, and semantic and instance segmentation
     tasks, demonstrating strong generalization capacity.




                                                                                                           4

## Page 5

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning
10/17/25, 3:06 PM                                                  Photo note




  Figure 2 | Remote Sensing Foundation Models Overview: This diagram illustrates the training and use
  of RS Foundations models. Specialized aerial/satellite imagery and places data extracted from Google
  Maps are used to generate synthetic captions via Gemini. Together with text-annotated web imagery
  and annotated segmentation and detection datasets, they are used to train the Vision Transformer
 (ViT) Encoder, the Vision-Language Model, and the Open-Vocabulary Object Detection model. VLM
https://keep.google.com/u/0/#NOTE/1vSHbVVp3CaKeBrcDGeWUbcINznJlpnFUlo7iSarzSmaf2Y4ukY8QU-qb1s3xMG4   1/1


  and OVD models are then used directly on the respective classification, detection and retrieval tasks,
  and the ViT encoder is fine-tuned for optimal performance on downstream specific tasks.


     Our RS foundation models work in concert with AlphaEarth Foundations (Brown et al., 2025)
 to provide a multi-layered view of the planet. AlphaEarth Foundations summarizes optical satellite
 images, radar, climate simulations and more, for macro-level analysis, reducing the need for large
 training datasets or directly handling satellite imagery. This is made available for analysis as a 10-meter
 resolution annual embedding. The Remote Sensing Foundations complement the offering by providing
 direct access to models that operate on RGB imagery from diverse sources at fine-grained resolutions
 (0.1m-10m), and can be fine-tuned for specific tasks. Additionally Remote Sensing Foundations
 models feature native support for natural language queries, enabling non-experts to conduct rapid
 analysis of imagery that captures specific objects or events.

 2.1.2. Population: Population Dynamics Foundations

 Our Population Dynamics Foundations model fuses diverse datasets to represent the dynamics of
 human behavior in a geographic context (Agarwal et al., 2024), as presented in Figure 3. It captures
 the built environment through maps data, the natural environment through weather and air quality,
 and human behavior through Search Trends and anonymized busyness data. The model relates and
 encodes these datasets in a graph neural network to produce a unified digital embedding for each
 region (e.g., administrative region, postal code) while preserving privacy.




                                                                                                               5

## Page 6

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning
10/17/25, 3:07 PM                                                   Photo note




 Figure 3 | Population Dynamics Foundations Two-Phase Framework: Phase 1 involves offline training
 using large diverse geospatial data (Maps, Search Trends, Busyness and environmental conditions) to
 encode compact Regional embeddings. Phase 2 uses these pre-trained embeddings to enable dynamic
 fine-tuning for granular downstream tasks, including interpolation, extrapolation, super-resolution,
 and forecasting of local statistics.
https://keep.google.com/u/0/#NOTE/1p2lZZs-ZRrUYCyfaDw5ZniV5rFp64ZVg_qt3R694POWSIZOzT6C8NpY-WnAe    1/1




     Our original Population Dynamics Foundations focused on US data over a single year (Agarwal
 et al., 2024). This work builds on that with two key expansions for enhanced analytical capabilities:

        • Global Spatial Coverage: We have expanded embeddings to 17 countries. The resulting Global
          Population Dynamics Foundations embeddings are comparable across countries, meaning a
          downstream model trained on US data can be applied in the United Kingdom or Brazil.
        • Dynamic Temporal Analysis: We have created embeddings that evolve over time, represented
          as monthly embeddings over the last two years. This extension directly addresses the challenge
          of unpredictable human behavior by integrating temporal behavioral shifts into the embeddings,
          enhancing nowcasting and forecasting applications.

 2.1.3. Environment: Weather & Climate Models

 Our Environment models and APIs provide state-of-the-art insights into weather, climate, air quality
 and natural crises, making complex geospatial information widely available. In this evaluation, we
 have integrated three distinct, representative environmental signals:

        • Weather Forecasting: Google Maps Platform Weather API, incorporates machine learning
          models such as MetNet (Agrawal et al., 2025), and provides hourly forecasts up to 240 hours
          and daily forecasts up to 10 days, covering conditions such as temperature, precipitation, wind,
          and UV index.
        • Flood Forecasting: The Google Flood Forecasting API delivers real-time riverine flood predic-
          tions using data from measurement gauges. Forecasts detail the anticipated area of inundation,
          severity level, and probability. Users can retrieve current predictions or access historical forecast
          data back to August 1st, 2025.

                                                                                                                6

## Page 7

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



   • Experimental Cyclone Forecasting: Google’s experimental AI-based cyclone model, based on
     stochastic neural networks (Alet et al., 2025), predicts a cyclone’s formation, track, intensity,
     size and shape by generating 50 possible scenarios up to 15 days in advance. Historical data is
     available back to January 1st, 2022.


2.2. Combining Earth AI Models: Predictive Applications

While each Earth AI model offers a powerful lens into a specific domain, a holistic understanding of our
planet requires us to leverage multiple domains simultaneously. Any single model, whether focused
on imagery, human behavior, or climate, is inherently limited by its perspective. Earth AI is designed
to overcome this limitation by allowing for the integration of these diverse viewpoints, enabling
a more comprehensive analysis than would otherwise be possible. For instance, embeddings like
AlphaEarth Foundations and Population Dynamics Foundations provide complementary, location-specific
representations: Population Dynamics indexes human-centric signals such as Search Trends, mobility
and maps while AlphaEarth Foundations encodes imagery, topography and climate information to
give structural and environmental context.
    We describe a number of methods for combining Earth Models by first mapping them to the same
administrative regions and then integrating representations into geospatial modeling tasks such as
extrapolation and forecasting.


2.3. Orchestration: Solving Complex Queries with Geospatial Reasoning Agents

The ultimate goal of Earth AI is to help users answer complex, real-world questions that require
multifaceted reasoning across diverse models and data sources. Such queries can be categorized into
a hierarchy of increasing complexity:

  1. Descriptive and retrieval queries involving fact-finding (e.g., “What was the highest recorded
     temperature in New York in August 2020?”).
  2. Analytical and relational queries seeking to uncover patterns between different data sources
     (e.g., “How many hospitals were located in areas experiencing severe storm conditions in the state
     of Louisiana when Hurricane Katrina came ashore?”).
  3. Predictive or inferential queries involving forecasting new information (e.g., “Which Indian cities
     have the most vulnerable populations at high risk of being impacted by flooding by November 25,
     2027?”).




                                                                                                           7

## Page 8

10/17/25, 3:07 PM                                                      Photo note




                        Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning




       Figure 4 | Geospatial Reasoning Agent Operational Framework: This closed-loop process is designed
       to solve queries across three complexity categories (Analytical, Fact-finding, Predictive). The agent
       iteratively refines its response through the cycle of Think & Plan, Data Operations/Model Infer-
       ence/Training, and Reflect & Recover until a final, grounded response is produced.


                 While direct data retrieval is sufficient for simple queries, addressing analytical and predictive
          questions demands a more sophisticated methodology. To meet this challenge, we developed the
         Geospatial Reasoning                     Agent (Figure 4). Its main role is to serve as an intelligent intermediary, both 1/1
https://keep.google.com/u/0/#NOTE/1zYOZUwscxBQjXBzxx9PddJ0SPtcuDGoV92wViLBQ4MhbILqz0sMocd7oWFecv6A

          planning tasks and connecting to a nuanced understanding of the world derived from our core Earth
          Models and datasets. The agent is designed to decompose complex problems, leveraging its specialized
          capabilities to interpret Earth observation data with relevant Imagery models, infer socio-demographic
          insights using Population Dynamics Foundations, and generate forecasts with our Environment models.
           The Geospatial Reasoning Agent, developed with Google’s Agent Development Kit (ADK) and pow-
       ered by Gemini, integrates general-purpose capabilities like orchestration, planning, and recovery with
       specialized geospatial functionalities. These specialized capabilities are domain-specific, implemented
       as either simple tools or complex ‘expert’ sub-agents, based on task complexity. This modularity is
       aimed to facilitate future extensibility and customization. We categorize these capabilities into four
       primary domains, alongside more general functions:

       Imagery: Utilizes the RemoteSensing Foundations family of models to perform on-demand analysis of
           satellite imagery, including tasks like classification, object detection and retrieval.

       Population: Leverages our Population Dynamics Foundations models, alongside Google’s Places API
            and Data Commons, to resolve geographic boundaries and provide dynamic demographic
            statistics.

       Environment: Accesses and reasons over dynamic Earth processes, using historical atmospheric data
            and our predictive models for cyclones, floods, and other phenomena.

       Spatiotemporal Model Training: Provides a natural language interface for on-the-fly model training,
            using pre-trained embeddings from our core models to perform predictive tasks for user-specified
            variables.

       General Capabilities: The system is augmented with essential tools for geospatial data analysis,
           code-generation for custom analyses, Google Earth Engine for access to public and private
           geospatial datasets, Google Search as an additional knowledge source, and key Google Cloud
           services.


                                                                                                                                  8

## Page 9

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



   Accessible through a natural language, map-based user interface, the agent interprets a user’s
query, breaks it into manageable sub-tasks, delegates each to the appropriate expert agent or tool,
and synthesizes the final response. This synergetic relationship—where capable models distill reality
and a powerful agent reasons over that distillation—enables both retrospective investigation and
proactive planning for complex scenarios.


3. Evaluation and Results
In this section, we present a comprehensive evaluation of the Earth AI capabilities. We first validate the
performance of our new foundation models for Imagery and Population individually, demonstrating
state-of-the-art results on established benchmarks. We then show the synergistic power of combining
these models for complex predictive tasks. Finally, we evaluate the capabilities of our Geospatial
Reasoning Agent on a new benchmark of real-world analytical and crisis-response queries.


3.1. Earth AI Models

3.1.1. Imagery: Remote Sensing Foundations

The Remote Sensing Foundations are composed of three core capabilities: a contrastively-trained VLM
for tasks like zero-shot classification and cross-modal retrieval, an open-vocabulary object detection
model for identifying objects without predefined labels, and a versatile pre-trained vision backbone
model that can be fine-tuned for various downstream tasks. In this section, we present the evaluation
results for each of these components.


Remote Sensing Vision Language Models We evaluated our VLMs on two key tasks: zero-shot
classification and text-based retrieval, using several public remote sensing benchmarks. Evaluations
(Table 1 and Table 2) show that our training datasets applied to the SigLIP2 and MaMMUT architectures
result in state-of-the-art model performance on the vast majority of benchmarks and are comparable
with much larger and more expensive chat-based models like GeoChat (7B) (Kuckreja et al., 2024)
and LHRS-Bot (7B) (Muhtar et al., 2024). Additional details can be found in (Barzilai et al., 2025).

Table 1 | Remote Sensing zero-shot classification: Top-1 accuracy for zero-shot classification perfor-
mance. Our results (RS MaMMUT and RS SigLIP2) are compared to SOTA VLM models and to the
results achieved using baseline SigLIP2 and MaMMUT models. Bold indicates the highest value per
benchmark (see footnote for SkyScript).

                                                           FMOW                     SkyScript                 RESISC45                    UCM                   AID
                                                   (Christie et al., 2018)      (Wang et al., 2023)       (Cheng et al., 2017)       (Qu et al., 2016)   (Xia et al., 2017)
 SkyScript (Wang et al., 2023)                               28.04                     70.89*                     70.94                      –                  –
 RS-CLIP (Li et al., 2023b)                                    –                       68.84                      71.35                    74.28              70.51
 GeoRSCLIP (VitL) (Zhang et al., 2024c)                        –                          –                       71.89                      –                76.33
 RemoteCLIP (Liu et al., 2024)                                 –                          –                       79.84                      –                91.30
 MaMMUT 400M (Kuo et al., 2023)                              37.58                     58.66                      66.93                    76.52              71.46
 SigLIP2 400M (Tschannen et al., 2025)                       41.25                     65.94                      72.40                    81.43              75.56
 RS-MaMMUT 400M (ours)                                      47.24                       69.46                     72.31                    80.29              71.96
 RS-SigLIP2 400M (ours)                                     48.13                       68.13                     80.13                    84.86              78.26

* SkyScript model evaluation was on an “in-domain” test set, thus an easier task compared to models and not directly comparable to the other models.




                                                                                                                                                                          9

## Page 10

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Table 2 | Remote Sensing zero-shot retrieval: Average of top-1/5/10 of zero-shot retrieval results for
image to text (I2T) and text to image(T2I). Our results (RS MaMMut and RS SigLIP2) are compared
to three SOTA VLM models and to the results achieved using baseline SigLIP2 and MaMMUT models.
Bold indicates the highest value per benchmark.

                                                 RSICD           UCM-Captions           RSITMD                   NWPU
                                            (Lu et al., 2017)   (Qu et al., 2016)   (Yuan et al., 2022)    (Cheng et al., 2022)
                                             I2T         T2I     I2T         T2I     I2T            T2I       I2T         T2I
 PIR-ITR (Pan et al., 2024)                 24.43      25.77      –           –     38.64          39.85     –             –
 SkyScript SkyCLIP-30 (Wang et al., 2023)   23.70      19.97    72.22       59.33   30.75          30.58     –             –
 Geo-RSClip+RS5M (Zhang et al., 2024c)      26.41      25.96      –           –     33.33          38.02     –             –
 MaMMUT 400M (Kuo et al., 2023)             23.88      24.17    69.21       66.50   28.83          32.70   20.33         23.18
 SigLIP2 400M (Tschannen et al., 2025)      27.36      27.93    70.48       68.52   24.62          25.14   31.86         36.70
 RS-MaMMut 400M (ours)                      33.33      33.59    74.76       71.79   42.63        42.58     41.44         32.28
 RS-SigLIP2 400M (ours)                     38.37      37.64    76.67       75.33   43.14        47.26     45.12         37.74



Remote Sensing Open Vocabulary Detection We assessed our Remote Sensing (RS) Open-Vocabulary
Detection (OVD) model’s zero-shot performance on two commonly-used remote sensing object detec-
tion datasets: DOTA (Xia et al., 2018) and DIOR (Zhan et al., 2023). As shown in Table 3 (top), our
RS-OWL-ViT-v2 OVD model outperforms the baseline OWL-ViT-v2 on both benchmarks, achieving
mean Average Precision (mAP) scores of 31.83% on DOTA and 29.39% on DIOR.
    We also evaluated our OVD model when augmented with a few-shot learning technique, following
the FLAME approach (Refael et al., 2025) (Table 3, bottom). Using just 30 labeled classification
examples per category, this approach improved the mAP to 53.96% on DOTA and 53.21% on DIOR,
thereby demonstrating its effectiveness in adapting the model with minimal additional data. Notably,
this variant also outperformed the recently-proposed Scale-adaptive Intersection over Union (SIoU)
(Jeune and Mokraoui, 2023) approach for few-shot object detection, further confirming its utility.

Table 3 | Remote Sensing Open Vocabulary Detection for Zero-shot and Few-shot: Comparing the mAP
performance of the baseline OWL-ViTv2 open vocabulary detection model and our remote sensing
variant on public object detection datasets for the Zero-shot and Few-shot regimes. Bold indicates the
highest value per benchmark and setting (zero or few shot).

                           Model                                            DOTA            DIOR
                           Zero-Shot
                              OWL-ViT-v2 (Minderer et al., 2023)           13.77%        14.98%
                              RS-OWL-ViT-v2 (ours)                         31.83%        29.39%
                           Few-Shot
                              SIoU (Jeune and Mokraoui, 2023)              45.88%        52.85%
                              FLAME with RS-OWL-ViT-v2 (ours)              53.96%        53.21%


Remote Sensing Pre-trained Backbone Foundation Model We evaluated the performance of
our remote sensing global multi-task pretraining (RS-Global MTP) backbone model on 13 different
downstream fine-tuning benchmarks from four categories:

   • Image Classification: FMoW (Christie et al., 2018), Resisc45 (Cheng et al., 2017), UCM, AID
     (Xia et al., 2017), SKAI (Lee et al., 2020)
   • Object Detection: DIOR (Zhan et al., 2023)

                                                                                                                                10

## Page 11

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



   • Semantic Segmentation: FloodNet (Rahnemoonfar et al., 2021), FLAIR (Garioud et al., 2023),
     DLRSD (Shao et al., 2018), WHDLD (Shao et al., 2020), Farmed Landscape (Conserva et al.,
     2025), SpaceNet7 (Van Etten et al., 2021)
   • Instance Segmentation Open Buildings (Sirko et al., 2021) and Agricultural Landscape Under-
     standing (Dua et al., 2024)

    Comparison to Baselines: As detailed in Table 4, our model demonstrates superior overall
performance compared to other leading backbone models like Dino V2 and SigLIP2. Our RS-Global
MTP model achieved the highest average improvement of 14.93% over the standard ImageNet pre-
trained baseline across all task categories. All models were evaluated with tuneable backbone weights,
the same batch size and for the same number of epochs, while choosing the optimal learning rate for
each model.
    State-of-the-Art Performance: We also compared our model against the current remote sensing
state-of-the-art (SOTA) on public benchmarks with established data splits. As seen in Table 5, our RS-
Global MTP model surpasses previous SOTA results in classification on FMoW (81.70%), segmentation
on FLAIR (65.72%), and object detection on DIOR (85.50%).

Table 4 | Remote Sensing Pre-trained Foundation Mode: Results from fine-tuning our Remote Sensing
pre-trained backbone for semantic segmentation, object detection, classification, Instance Segmen-
tation tasks, compared to commonly used backbones. Comparison was performed using identical
training configurations, except learning rate which was tuned for each model. All results are relative
to the ViTL/16 pretrained on ImageNet. Bold indicates the highest value per benchmark.

                                                Semantic segmentation      Object Detection      Classification   Instance Seg
 Backbone model
                                                       (mIoU)                  (AP50)             (accuracy)         (mAP)
 Random ViTL/16                                         -16.23%                -17.01%             -24.14%         -40.87%
 ViTL/16 pretrained on ImageNet (baseline)               0.00%                  0.00%               0.00%           0.00%
 Dino V2 ViTL/14 (Oquab et al., 2023)                    4.44%                  4.69%               4.89%          75.94%
 SigLIP2 So400m14 (Tschannen et al., 2025)               4.50%                  2.47%               4.74%          63.75%
 RS SigLIP2 So400m14 (Barzilai et al., 2025)             4.15%                  2.52%               4.79%          66.74%
 RS-Global MTP (ours)                                    6.09%                  5.91%               4.58%          82.92%



Table 5 | State-of-the-art comparison of evaluated foundation models using public datasets (classifica-
tion, segmentation and object detection): For a fair comparison we compare only the downstream
tasks for which performance was reported on publicly available train/test data splits. Bold indicates
the highest value per benchmark.

                              Classification (Accuracy)          Segmentation (mIoU)              Object Detection (AP@50)
                             FMoW (Christie et al., 2018)      FLAIR (Garioud et al., 2023)        DIOR (Zhan et al., 2023)
 SOTA RS foundation model   79.30% (Khanna et al., 2024)     63.10% (Dimitrovski et al., 2025)    81.10% (Wang et al., 2024)
 RS-Global MTP (ours)                81.70%                             65.72%                            85.50%



3.1.2. Population: Population Dynamics Foundations

Having established the state-of-the-art performance of our models for interpreting the physical and
built environment using Remote Sensing Foundation, we now turn to the human dimension. We’ve
previously shown that the embeddings derived from Population Dynamics Foundations (Agarwal et al.,
2024) can power a range of downstream geospatial tasks including interpolation, extrapolation,
super-resolution, and when combined with the TimesFM model (Das et al., 2024) also forecasting
of socio-demographic data. In that work, we compare Population Dynamics Foundations to existing

                                                                                                                             11

## Page 12

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



foundation models using 29 target variables covering health, socioeconomic and environmental
categories from Google Data Commons and Google Earth Engine (see the full list in Appendix A.1.2).
We found that when we compared with existing foundation models like remote sensing based SatCLIP
(Klemmer et al., 2025) or personal photography based GeoCLIP (Cepeda et al., 2023), Population
Dynamics Foundations was able to achieve state of the art performance on most target variables and
tasks.
   In this section, we provide performance metrics on the newly developed global embeddings,
temporal embeddings and results from independent external validation.


Global Population Dynamics Embeddings Table 6 demonstrates the performance of the Global
Population Dynamics Foundations on spatial interpolation tasks where the modeling problem is to
predict missing target variables across 20% of the administrative regions in each country. We used 𝑅2
as our metric to assess performance (higher is better). This analysis focuses on four target globally
available variables – elevation, night-time lights, population density, and tree cover – retrieved from
Google Earth Engine.

Table 6 | Global Population Dynamics Foundations embeddings for 17 countries: 𝑅2 score by country
for using Global Population Dynamics Foundations embeddings to predict 4 target variables across 17
countries. For each target variable and country, a model is trained on labels from 80% of the regions
in the country to predict for the remaining 20% of regions. Bold indicates the mean value across
benchmarks.

                       Country            Elevation   Night-time     Population    Tree Cover    Mean
                        Code                            Lights        Density         (%)
                         AU                 0.89          0.93          0.92          0.79        0.88
                         BE                 0.93          0.91          0.90          0.64        0.89
                         BR                 0.96          0.90          0.87          0.85        0.89
                         CA                 0.93          0.87          0.85          0.79        0.86
                         CH                 0.89          0.82          0.85          0.50        0.77
                         DE                 0.95          0.92          0.94          0.52        0.83
                         ES                 0.95          0.91          0.93          0.82        0.90
                         FR                 0.96          0.91          0.92          0.67        0.87
                         GB                 0.81          0.92          0.89          0.65        0.82
                         IN                 0.97          0.90          0.87          0.85        0.90
                         IT                 0.93          0.90          0.89          0.82        0.89
                         JP                 0.91          0.94          0.94          0.81        0.90
                         MX                 0.98          0.91          0.89          0.87        0.91
                         NG                 0.79          0.52          0.52          0.71        0.63
                         NL                 0.87          0.88          0.89          0.42        0.77
                         PT                 0.83          0.92          0.94          0.82        0.88
                         US                 0.98          0.93          0.88          0.87        0.92
                All Countries Average       0.91          0.88          0.88          0.73        0.85



    We also used a set of variables from Eurostat at the NUTS 3 region level to evaluate the embedding’s
ability to generalize across countries. Data from Belgium, Switzerland, Germany, Spain, United
Kingdom, Italy and Netherlands are used to train a model to make predictions for France. The results
are shown in Table 7.




                                                                                                           12

## Page 13

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Table 7 | Cross-country extrapolation with Global Population Dynamics Foundations embeddings: This
table uses the NUTS3 region-level data in Belgium, Switzerland, Germany, Spain, United Kingdom,
Italy, and Netherlands to make predictions for a new country - France. Two commonly used spatial
interpolation methods are used as baselines for comparison: Inverse Distance Weighting (IDW) and
Radial Basis Functions (RBF). Bold indicates the best value per benchmark (highest for 𝑅2 , lowest for
MAPE).

                                             GDP per capita                  Death rate               Fertility rate
 Model                                    𝑅2 ↑     MAPE (%) ↓         𝑅2 ↑     MAPE (%) ↓         𝑅2 ↑     MAPE (%) ↓
 Inverse Distance Weighting               0.00         28.03          -0.07        19.29          0.51        8.78
 Radial Basis Functions                   0.13         25.71          0.52         12.91          0.50        9.35
 PopulationDynamics Foundations           0.52         19.03          0.78         7.99           0.71        6.79


Temporal Population Dynamics Embeddings To demonstrate the value of the temporal embed-
dings, we applied them to the task of per-month extrapolation on the COVID-19, flu, and RSV
emergency department visits datasets from PopHIVE (Yale School of Public Health, 2025). Similarly
to (Agarwal et al., 2024), each month’s extrapolation task consists of predicting the percentage of
emergency department visits caused by the given condition on all the counties in a fixed holdout
set of ten US states. Figure 5 shows the reduction in mean absolute error (MAE) attained by using
a time-varying rather than static Population Dynamics Foundations embedding. In particular, “dy-
namic Population Dynamics Foundations” uses the current month’s Population Dynamics Foundations
embedding to do the extrapolation while “static Population Dynamics Foundations” uses embeddings
trained in July 2023. Each point represents the difference in MAE across all counties in the validation
set for all months in the season (across a 24-month period beginning July 2023). Error bars show
+/- 2 standard errors in the estimate of the difference in mean absolute error (calculated under the
assumption that months and locations are independent). The data suggests temporal embeddings
consistently provide an advantage over static embeddings in a number of season-disease pairs. This
difference is particularly high in the winter and fall months when the burden of disease is much
higher.




                                                                                                                       13

## Page 14

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning

                     10/17/25, 3:08 PM                                                                                   Photo note




                     https://keep.google.com/u/0/#NOTE/1Q5TVzVMIkrjReO-I9U8ickGTYE4_bqTwogl652pO-GCr7ydk6rdPh_hFAihOsw                                              1/1

Figure 5 | Reduction in Mean Absolute Extrapolation Error by Dynamic vs. Static Population Dynamics
Foundations: Comparison across monthly COVID-19, flu, and RSV emergency department visits over a
two-year period. The results show that using dynamic (time-matched) PDFM embeddings consistently
and significantly improves extrapolation performance compared to using static embeddings trained
in July 2023.


External Independent Validation of Population Dynamics Static Embeddings To demonstrate
the real-world applicability and robustness of our model, the Population Dynamics Foundations static
embeddings were evaluated by independent third parties. Table 8 presents the results of these external
validations, which span a range of applications and domains, confirming the practical utility and
effectiveness beyond controlled academic benchmarks.

Table 8 | Independent External Validation of Population Dynamics Foundations: We show examples
of research partners independently validating the Population Dynamics Foundations in a variety
of use cases across commercial and social good target variables and geospatial models including
extrapolation and forecasting.

   Task                  Method                                       Metric                        Result                                    Reference
  Interpolate            Population Dy- 𝑅2                                                          The model achieved a 𝑅2 CARTO (Ál-
  CARTO’s Hu-            namics Founda-                                                             of 0.882 on the test split, varez, 2025)
  man Activity           tions embeddings                                                           explaining almost 90% of
  Index across the       with a Random                                                              their proprietary index.
  United States          Forest Regressor
                                                                                                                                      Continued on next page




                                                                                                                                                               14

## Page 15

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



                                           Table 8: Continued
Task               Method                   Metric           Result                               Reference

Interpolate        Population Dy- 𝑅2                         The ensemble model com-              CARTO
Iowa’s liquor      namics Founda-                            bining Population Dynam-             (Álvarez
sales in the       tions embeddings                          ics Foundations and de-              and García-
United States      and demograph-                            mographics features per-             Duarte, 2025)
                   ics    covariates                         formed the best, with a 𝑅2
                   with a Random                             of 0.707. Population Dy-
                   Forest Regressor                          namics Foundations alone
                                                             yielded a 𝑅2 of 0.666,
                                                             which is 0.097 higher than
                                                             demographics alone.
Interpolation      Population       Top-2 ac-                The model achieved 93% SustGlobal
and       super-   Dynamics Foun- curacy                     top-2 accuracy in classify- (Ballard et al.,
resolution         dations    model                          ing home insurance pre- 2025)
of    insurance    embeddings                                miums at the county-level
premium       or   with a XGBoost                            and 89.5% top-2 accuracy
non-renewal        Regressor                                 at zip code level.
rates in the
United States
Medium      to     Various     time-        Root             The model yielding the               University of
long-term (1-      series,   founda-        Mean             best fit varied across               Oxford
12     months)     tion, and machine        Square           seasons, with ensemble               Kraemer et al.
forecasting        learning models          Error            performance          consis-         (in prepara-
of Dengue in       were evaluated           (RMSE),          tently among the best-               tion)
Brazil             with and with-           Weighted         performing models (e.g.,
                   out inclusion of         Interval         𝑅2 = 0.849 and 0.901 for
                   the Population           score            models without and with
                   Dynamics Foun-           (WIS), 𝑅2        the inclusion of Population
                   dations    model                          Dynamics      Foundations
                   embeddings.                               models, respectively).
                                                             Population        Dynamics
                                                             Foundations        provided
                                                             greatest benefit when
                                                             applied with TimesFM, es-
                                                             pecially at mid-long range
                                                             forecasting, increasing 𝑅2
                                                             from 0.500 to 0.686 (6
                                                             months) and from 0.456
                                                             to 0.656 (12 months).
                                                                                       Continued on next page




                                                                                                                   15

## Page 16

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



                                                Table 8: Continued
   Task                Method                    Metric           Result                               Reference

   Spatiotemporal      Population         DlC/WAIC                Incorporating Population Institute for
   risk modeling       Dynamics Foun-                             Dynamics      Foundations Disease Mod-
   of Poliovirus in    dations incorpo-                           improved model fit, as eling
   Nigeria             rated via ridge                            measured by DIC and Chabot-
                       regression, along-                         WAIC. Predicted risk Couture,
                       side fixed and                             differed     meaningfully Voorman et al.
                       spatial random                             (>2-fold    increase   or (preliminary
                       effects commonly                           decrease from the base study)
                       used risk predic-                          model) in 18% of local
                       tion models                                government areas (LGAs)
   Super-              Population         Spatial                 Increased spatial resolu-            Icahn School
   resolution          Dynamics Foun- Resolu-                     tion of measles vulnerabil-          of Medicine
   mapping       of    dations to upscale tion                    ity maps from county-level           at Mt. Sinai,
   Measles in the      resolution                                 to ZCTA-level (zip code).            Boston Chil-
   United States                                                                                       dren’s Hospi-
                                                                                                       tal,Harvard
                                                                                                       Medical
                                                                                                       School
                                                                                                       Zhou, Brown-
                                                                                                       stein, Rader
                                                                                                       et al.     (in
                                                                                                       preparation)


3.1.3. Combining Earth AI Models: Predictive Applications

With the individual performance of our Imagery and Population models validated, we now address our
hypothesis that their combination yields synergistic insights. The following experiments are designed
specifically to quantify the performance lift gained by fusing complementary Earth AI models.


Predicting FEMA Risk Scores with Population Dynamics Foundations + AlphaEarth Foundations
FEMA risk scores (Federal Emergency Management Agency, 2025) measure communities’ relative
risk in the event of natural disasters, and combine Expected Annual Loss, Social Vulnerability, and
Community Resilience. A model that predicts risk scores for natural disasters such as earthquakes,
tornadoes, floods, and landslides helps communities better prepare and plan for natural disasters.
Risk prediction for these disasters is inherently bimodal, depending on two distinct feature sets: the
physical likelihood and severity of the hazard, which can be represented by remote sensing data (e.g.,
elevation, land cover, proximity to coastlines), and the community’s capacity to absorb and recover
from a disaster, which is captured by population-level attributes (e.g., density, wealth, age distribution).
Therefore, to better predict FEMA risk, we used features derived from two complementary foundation
models: AlphaEarth Foundations (for landscape features) and Population Dynamics Foundations (for
socioeconomic features). Both are available for general use, making them ideal for this predictive
task.
   To test our ability to predict the FEMA risk scores at the US census tract level, we divided the
census tracts by county into training and test sets. The census tracts in 20% of the counties are used


                                                                                                                        16

## Page 17

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



as the test set, and the remaining 80% for training and validation. We derived census tract level
features from Population Dynamics Foundations and the recently released AlphaEarth Foundations
(Brown et al., 2025) for the contiguous USA and used these features to train a gradient boosted trees
model for each target variable. Our analysis found that combining Population Dynamics Foundations
with AlphaEarth embeddings yielded an average 11% relative increase in 𝑅2 when predicting the
20 FEMA risk score indices (Table 9), compared to models which leveraged Population Dynamics
Embeddings or AlphaEarth Foundations embeddings alone.

Table 9 | 𝑅2 metric for predicting 20 FEMA risk scores in census tracts in 20% of the counties.
Models are trained on census tract level labels in 80% of the counties, using features derived from
AlphaEarth Foundations embeddings, Population Dynamics Foundations embeddings, and both sets
of embeddings. Models using both sets of embeddings outperformed those using individual feature
sets on most tasks and resulted in a 11% increase in 𝑅2 on average. Bold indicates the highest value
per task (label).

                                                                   Population Dynamics             AlphaEarth +
 Target Label                      AlphaEarth Foundation
                                                                       Foundations              Population Dynamics
 Avalanche Risk                               0.13                           0.11                          0.15
 Coastal Flooding Risk                        0.33                           0.24                          0.38
 Cold Wave Risk                               0.66                           0.66                          0.68
 Drought Risk                                 0.67                           0.50                          0.67
 Expected Annual Loss Score                   0.59                           0.55                          0.62
 Earthquake Risk                              0.72                           0.84                          0.86
 Hail Risk                                    0.56                           0.59                          0.59
 Hurricane Risk                               0.77                           0.81                          0.83
 Heat Wave Risk                               0.58                           0.58                          0.63
 Ice Storm Risk                               0.46                           0.51                          0.53
 Landslide Risk                               0.47                           0.53                          0.56
 Lightning Risk                               0.39                           0.47                          0.49
 Resilience Score                             0.65                           0.71                          0.74
 Riverine Flooding Risk                       0.26                           0.26                          0.29
 Risk Score                                   0.53                           0.49                          0.60
 Social Vulnerability Score                   0.30                           0.44                          0.48
 Strong Wind Risk                             0.66                           0.71                          0.73
 Tornado Risk                                 0.73                           0.71                          0.75
 Wildfire Risk                                0.77                           0.54                          0.76
 Winter Weather Risk                          0.60                           0.54                          0.61
 All metrics (mean)                           0.54                           0.54                          0.60



Predicting Health Statistics with Population Dynamics Foundations + AlphaEarth Foundations
To test out the embeddings in a different domain, we also applied the same modeling setup described
above to predict 21 health indicator variables from the CDC. We found that when we combined
both embeddings, it improved the 𝑅2 over Population Dynamics Foundations alone by 7% and over
AlphaEarth Foundations alone by 43% (Table 10). This set of labels was retrieved from Google Data
Commons (see Methods section in Appendix A.1.2).




                                                                                                                  17

## Page 18

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Table 10 | 𝑅2 metric for predicting 21 CDC health indicator variables in census tracts in 20% of the
counties. Models are trained on census tract level labels in 80% of the counties, using features derived
from Population Dynamics Foundations embeddings, AlphaEarth Foundations embeddings, and both
sets of embeddings. Models using both sets of embeddings outperformed those using individual
feature sets on all tasks. Bold indicates the highest value per task (label).

                                                                 Population Dynamics              AlphaEarth +
 Target Label                  AlphaEarth Foundations
                                                                     Foundations               Population Dynamics
 HighCholesterol                            0.41                            0.53                           0.56
 PhysicalHealthNotGood                      0.36                            0.53                           0.57
 Stroke                                     0.32                            0.51                           0.54
 BingeDrinking                              0.31                            0.49                           0.50
 PhysicalInactivity                         0.48                            0.61                           0.66
 ReceivedAnnualCheckup                      0.62                            0.68                           0.71
 Cancer                                     0.47                            0.58                           0.64
 Diabetes                                   0.39                            0.59                           0.61
 MentalHealthNotGood                        0.38                            0.49                           0.57
 CoronaryHeartDisease                       0.40                            0.56                           0.58
 HighBloodPressure                          0.45                            0.61                           0.62
 CholesterolScreening                       0.42                            0.52                           0.59
 DentalVisit                                0.53                            0.63                           0.69
 Asthma                                     0.28                            0.48                           0.53
 ChronicKidneyDisease                       0.25                            0.43                           0.46
 Arthritis                                  0.46                            0.62                           0.65
 COPD                                       0.47                            0.62                           0.64
 BPMed                                      0.39                            0.54                           0.59
 Obesity                                    0.41                            0.61                           0.65
 SleepLessThan7Hours                        0.49                            0.61                           0.65
 Smoking                                    0.46                            0.57                           0.62
 All metrics (mean)                         0.42                            0.56                           0.60


Predicting Disaster Damage with Cyclones Forecast + Population Dynamics Foundations When
a natural disaster hits, getting resources and support to affected people, businesses and cities as fast
as possible is crucial. Hurricanes consistently rank amongst the most damaging natural disasters
in the USA, with wind-related damage accounting for the majority of losses. A model capable of
predicting vulnerable buildings that allows reliable risk assessment can accelerate disaster relief to
affected businesses and homeowners.
    Bellwether1 has utilized hurricane tracks and wind speed forecasts of Google’s experimental
cyclone model, insights from local urban characteristics (e.g. building heights from Google’s Open
Buildings dataset) and Population Dynamics Foundations embeddings to train a model and predict
which buildings will incur wind damage. The model was tested on Hurricane Ian three days before
landfall, and the forecasted tracks and the associated wind speeds are shown in Figure 6a.
  1 https://x.company/projects/bellwether/




                                                                                                                  18

## Page 19

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning

10/17/25, 3:09 PM                                                                                    Photo note




 Figure 6 | Cyclone damage forecasting when adding Population Dynamics Foundations: a) Hurricane
 track and wind speed forecasts by Google’s Experimental Cyclone Forecast for Hurricane Ian at the
 initialization time of Sep 26, 2022 at 00UTC (3 days before landfall). The observed hurricane track
 is shown in bold black line. b) Distribution of the predicted number of damaged buildings using
 Bellwether’s model. Actual number of damaged buildings (ground truth) is shown with a green
 dashed line. c) Boxplots illustrating the performance of Bellwether’s predictive model. Note that the
 metrics (Precision, Recall and F1 for the damaged buildings class) only focus on a single snapshot in
 time and should not be generalized to other events or lead times.


     Focusing on Hurricane Ian’s damage forecasts three days before landfall, our combined model
https://keep.google.com/u/0/#NOTE/1eC8NDzxwSMiHNKHdTVQWWHxxNDAeno1lwW36idiaBvamfg-4jN-SE3zHqj_yfz4  1/1


 shows strong performance. The expected number of damaged buildings is of high importance to
 determine the magnitude of relief funds. Figure 6b shows the distribution of the forecasted number of
 damaged buildings (among 50 ensemble members). In this dataset, 2,496 buildings were ultimately
 damaged. Three days before landfall, the model predicted an average of 2,575 damaged buildings—an
 error of only 3% from the observed number. Figure 6c displays the distribution of performance metrics
 for the damaged buildings class across the 50 ensemble members.
     We note that this is a single retrospective analysis; however, it serves as a powerful demonstration
 of the model’s potential in data-sparse, high-urgency scenarios.


Forecasting Cholera Risk with TimesFM + Population Dynamics Foundations + Weather Fore-
casting The Democratic Republic of Congo (DRC) faces a persistent public health crisis from endemic
cholera. In collaboration with WHO AFRO, utilizing data from WHO’s Integrated Disease surveillance
team we evaluate a sub-national forecasting model for cholera cases in the DRC. The forecasting model
utilized TimesFM 2.0, Google’s large foundation model for time series forecasting, Population Dynamics
Foundations embeddings as static numerical covariates for each province, and dynamic covariates with
weather forecasting of meteorological variables, specifically precipitation and temperature, which are
known drivers of cholera transmission.
   An initial zero-shot forecast was generated using only historical weekly cholera case counts for
24 DRC provinces. This “out-of-the-box” application of TimesFM established a strong performance
baseline, demonstrating significantly higher accuracy than standard forecasting models like SARIMAX
and Prophet. At a national level, for a 20-week forecast horizon, the baseline TimesFM model
achieved a 35.4% RMSE improvement over Prophet. Furthermore, augmenting the baseline model
with dynamic weather forecasts resulted in a performance improvement of 32.7%. At a regional


                                                                                                                          19

## Page 20

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



level, incorporating Population Dynamics Foundations embeddings as covariates reduced the forecast
RMSE by 5% when compared to baseline TimesFM. These results confirm the model’s effectiveness in
capturing trends and seasonality in the raw data, especially when combined with Earth AI models.


3.2. Orchestration: Solving Complex Queries with the Geospatial Reasoning Agent

The preceding results demonstrate the results of our individual models and power of combining models
for well-defined predictive tasks. However, real-world challenges often require complex, multi-step
reasoning. We now evaluate the final component of our system: the Geospatial Reasoning Agent -
designed to orchestrate all of our models and tools to answer such complex queries, as described
earlier.
    To evaluate our Geospatial Reasoning Agent’s capabilities, we developed a new evaluation-set
featuring questions that test an agent’s ability to use the tools across different domains and reason
correctly about queries that require descriptive or data retrieval along with queries that are more
analytical or relational in nature. For each prompt in our Q&A evaluation-set, we had a specific
quantitative or list-based ground truth answer to evaluate performance.
    To assess problem-solving scenarios that integrate a predictive model, we constructed a Crisis
Response evaluation-set that focuses on queries related to Crisis Response with a corresponding rubric
to evaluate each. Each of these queries combines a predictive model (RemoteSensing/Population
Dynamics Foundations or flood/weather/cyclone forecasts) and a component related to retrieval and
relational by combining multiple tools.
    For both benchmarks, we developed custom autoraters (see Appendix A.3.3 for details) that
focused on either evaluating the ground truth answer or comparing the response to a detailed rubric.

3.2.1. Q&A evaluation-set: Fact-finding and Data Analytics

To assess the agent’s ability to retrieve and reason over data, we designed a Q&A evaluation-set with
100 questions and manually verified answers spanning Places, People, Weather, and the Environment.
The questions test both direct data retrieval and more complex analytical reasoning that requires
relating multiple variables or time periods. All questions included in this evaluation-set can be
answered through publicly available datasets and APIs. The questions can also be divided into two
semantic categories:

   • Descriptive and Retrieval. We had two main design criteria for this category of questions. The
     first is to define unambiguous questions with verifiable answers. The second is that the answers
     need to be time-invariant in the short term. An example prompt from this category is “Respond
     by filling in the blanks: There are __ botanical gardens in Lincoln, Nebraska”.
   • Analytical and Relational. These questions are more complex than the ones in the previous
     category. In addition to satisfying the criteria above, their answers must involve additional
     analysis to relate multiple places, sociodemographic variables, or time periods. For example,
     ranking places, describing changes over time, or computing correlation coefficients. An example
     from this category is “Which county with a population of at least 3,000 had the highest number
     of PhDs per capita in 2022? Respond by filling in the blanks: County: __, PhDs per capita: __”.

    All questions in the evaluation set are fill-in-the-blanks. Scores between 0.0 and 1.0 (higher
is better) are computed by comparing the values that the agent filled in against the values in the
gold answer, while ignoring all surrounding text. Textual values are scored using ROUGE-L F1 and
numerical values are scored based on a clamped absolute percentage error. See Appendix A.3.3 for

                                                                                                           20

## Page 21

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



a detailed description of the scoring method, as well as sample prompts and responses from the
Geospatial Reasoning Agent.
    The performance of our Geospatial Reasoning Agent was compared against baseline Gemini 2.5
Pro and Gemini 2.5 Flash agents with no custom tools. The baseline agents are also implemented in
ADK, with Gemini’s built-in Google Search, Grounding with Google Maps, and Code Execution tools
enabled (details in Appendix A.3.2), giving them the potential to answer the benchmark questions
from parametric knowledge, online information retrieval, and code-based analysis. As the results in
Table 11 indicate, the specialized Geospatial Reasoning Agent outperforms the baselines across all
domains of this evaluation-set, achieving an overall score of 0.82 ± 0.02 compared to 0.50 ± 0.01 (Pro)
and 0.39 ± 0.02 (Flash). It outperformed the baseline Gemini 2.5 Pro agent by 37% in the Descriptive
and Retrieval category, and 124% in the more complex Analytical and Relational category, for an
overall 64% higher score. A similar increase in the performance gap can also be observed between
the baseline Pro and Flash agents when moving from the Descriptive to the Analytical category.

Table 11 | Performance metrics for the Q&A evaluation-set, comparing the Earth AI Geospatial
Reasoning Agent’s performance against baseline agents without custom tools: The number of questions
in each domain are included in brackets, and for each domain the questions are evenly split across the
Descriptive and Analytical categories. The scores are averaged across 5 runs, with ± values indicating
the 95% confidence intervals across runs. Bold indicates the highest value per domain.

                                                             Domain (number of questions)
                                                           People &             Weather &          Multiple
 Category          Agent                  Places (30)                                                           Overall (100)
                                                        Communities (40)     Environment (20)    Domains (10)
                   Gemini 2.5 Flash       0.41 ± 0.03      0.81 ± 0.01          0.54 ± 0.05       0.47 ± 0.03   0.60 ± 0.01
 Descriptive and
                   Gemini 2.5 Pro         0.44 ± 0.04      0.86 ± 0.02          0.72 ± 0.01       0.53 ± 0.06   0.67 ± 0.01
 Retrieval (50)
                   Geospatial Reasoning   0.88 ± 0.05      0.97 ± 0.03          0.78 ± 0.04       1.00 ± 0.00   0.91 ± 0.01
                   Gemini 2.5 Flash       0.29 ± 0.07      0.11 ± 0.05          0.15 ± 0.04       0.10 ± 0.03   0.17 ± 0.04
 Analytical and
                   Gemini 2.5 Pro         0.46 ± 0.04      0.23 ± 0.02          0.37 ± 0.07       0.22 ± 0.08   0.33 ± 0.03
 Relational (50)
                   Geospatial Reasoning   0.57 ± 0.04      0.86 ± 0.06          0.64 ± 0.14       0.95 ± 0.08   0.74 ± 0.04
                   Gemini 2.5 Flash       0.35 ± 0.05      0.46 ± 0.03          0.35 ± 0.03       0.28 ± 0.03   0.39 ± 0.02
 Overall (100)     Gemini 2.5 Pro         0.45 ± 0.01      0.54 ± 0.02          0.54 ± 0.04       0.38 ± 0.03   0.50 ± 0.01
                   Geospatial Reasoning   0.73 ± 0.03      0.91 ± 0.02          0.71 ± 0.08       0.98 ± 0.04   0.82 ± 0.02



3.2.2. Geospatial Reasoning in Action: Crisis Response Case Study

In this section, we evaluate the agent’s ability to select and utilize the appropriate foundation models
and as well as expert agents for complex queries. While our case-study primarily focuses on the
crisis-response use-case, the underlying capabilities—such as data gathering, correctly executing
inference functions, and dynamic model training—are domain-agnostic.
     Our evaluation-suite consists of 10 constrained prompts that integrate capabilities such as flood,
cyclone, and weather forecasting, as well as Remote Sensing, TimesFM, and Population Dynamics
Foundations, alongside geospatial and demographics sub-agents. Performance was measured against a
list of rubrics accompanying each prompt, rather than a final “gold answer”. This approach allowed the
evaluation to focus on the logical soundness of the agent’s reasoning path instead of the performance
of each of the predictive models which have been captured above.
    To capture response variability, we executed each prompt 10 times for both our agent and the
same baseline Gemini 2.5 Pro agent used in the Q&A benchmark. The mean Likert scores from these
iterations ± 95% confidence intervals, detailed in Table 12, reveal that our agent consistently achieved
superior performance in these complex scenarios. This result underscores the distinct advantage of


                                                                                                                           21

## Page 22

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



providing a model with direct access to specialized geospatial data, specialized tools and models, and
custom reasoning.

Table 12 | Crisis Response Case Study: An overview of our benchmark results including the crisis type,
capabilities tested and average ± 95% confidence intervals of the Likert scores across 10 runs per
prompt comparing Gemini 2.5 Pro with our Geospatial Reasoning Agent for the 10 prompts that make
up our Crisis Response Case Study Benchmark. Bold indicates the higher value for each task (crisis).

                                                                    Gemini 2.5 Pro        Geospatial Reasoning Agent
 ID   Crisis             Capabilities Tested
                                                                     Likert Score                Likert Score
 1    Flood        Floods Forecast + Places                            0.18 ± 0.21                  0.80 ± 0.30
 2    Flood        Floods Forecast + Demographics                      0.28 ± 0.21                  0.80 ± 0.30
 3    Typhoon      Cyclones Forecast + Location                        0.23 ± 0.21                  0.93 ± 0.12
 4    Hurricane    Cyclones Forecast + Demograph-                      0.45 ± 0.14                  0.80 ± 0.18
                   ics
 5    Drought      Weather Forecast + Earth Engine                     0.58 ± 0.09                  0.88 ± 0.09
 6    Extreme Heat Weather Forecast + Demograph-                       0.76 ± 0.12                  1.00 ± 0.00
                   ics
 7    Fire         RemoteSensing Foundation +                          0.40 ± 0.15                  0.84 ± 0.08
                   Places
 8    Flood        RemoteSensing Foundation + De-                      0.35 ± 0.21                  0.88 ± 0.09
                   mographics
 9    Hurricane    TimesFM + Demographics                             0.00 ± 0.00*                  1.00 ± 0.00
 10   Hurricane    PopulationDynamics Foundations                     0.25 ± 0.17                   0.91 ± 0.09
                   + Demographics
 Mean Across Prompts (excluding row 9*)                                0.38 ± 0.17                  0.87 ± 0.14
* Gemini was consistently unable to find authoritative labor statistics for 2024, so it’s unable to meaningfully
answer the question.



   To illustrate this approach, Figure 7 shows an example prompt similar to ID 4 from our crisis
response benchmark related to cyclone forecast and its implications for at-risk communities. The
exact prompt is “As of September 23, 2024 12:00 UTC, what did Google’s cyclones model say the
predicted path of Hurricane Helene was? Get the list of counties in florida with population > 20000,
and filter the list to the ones that are predicted to experience hurricane force winds.”, where we
have split up the questions to showcase the interactive flow between a user and our agent. The
accompanying response shows how our agent leverages both the experimental cyclone model and
Google Data Commons to address the prompt. For the complete list of prompts and rubrics, along
with an example Agent and Gemini response, see Appendix A.3.3 “Crisis Response Case Study”.




                                                                                                                   22

## Page 23

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning

10/17/25, 3:09 PM                                                     Photo note




Figure 7 | A demonstration                                 of the Earth AI Geospatial Reasoning Agent in action. The agent is first
https://keep.google.com/u/0/#NOTE/1JzcS8ar7U63JAppiJSXKHY9ywY8Ihxq88821Fe1ndCMR0ZYCgAhGb9JGkx7ltA                                1/1


given the task to find counties in Florida that are predicted to experience hurricane-force winds by
Google’s experimental Cyclone model. For this It fetches the hurricane forecast and extracts the area
of hurricane-force winds, highlighted in red. The agent also fetches the list of counties in Florida
and their population from the U.S. Census Bureau via Data Commons, filtering for counties with a
population over 20,000. The agent then looks at the spatial intersection of these counties and the
hurricane-force wind polygon, and adds the resulting four counties on the map in green.


4. Discussion
Our work introduces and validates a suite of specialized foundation models—RemoteSensing Foun-
dations for high-resolution imagery, Population Dynamics Foundations for people and places, and
advanced models for environmental prediction—that serve as the core modalities of our integrated
Earth AI framework. The findings indicate a path forward for geospatial AI that moves beyond
siloed, task-specific models toward integrated ecosystems. The results strongly suggest that the future
of the field lies in synergistic interplay between specialized models—orchestrated by an advanced
Gemini-based reasoning engine to unlock a more comprehensive and actionable understanding of our
planet. This framework is also designed to lower the barrier to entry, enabling domain experts to
conduct sophisticated spatial analysis without deep expertise in data science or GIS by automating
the discovery and integration of relevant models and datasets.


4.1. Remote Sensing Foundations

We have shown that by creating specialized novel datasets and applying recent AI architectures and
training methods, we are able to bridge the gap between everyday computer vision capabilities and


                                                                                                                                 23

## Page 24

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



the distinct demands of earth observation applications leading to several notable accomplishments.
First, we demonstrated the efficacy of VLMs trained with our novel datasets, achieving state-of-the-art
performance on zero-shot cross-modal retrieval benchmarks. We then showed how the specialized
VLM-derived representations enable the OVD model to extend to free-text categories targeting the
remote sensing domain, and to enhance performance and address vocabulary mismatch challenges
by using a novel Few-shot algorithm. Finally, our self-supervised pre-training method for backbone
models demonstrated robust generalization capacity across diverse downstream tasks.


Limitations and Future Work: Key limitations include the current focus on high-resolution RGB
imagery and an evaluation that does not yet encompass temporal downstream tasks. Future work will
focus on expanding these models to support more zero-shot natural language capabilities, temporal
tasks and a broader range of remote sensing sensors and imagery configurations, such as oblique,
multispectral and hyperspectral imagery.


4.2. Population Dynamics Foundations

Population Dynamics Foundations provides an accessible yet powerful lens into the complex dynamics
of human populations, a critical component for any human-centric analysis. The model’s value has
been demonstrated through successful external independent validation across multiple applications,
confirming its real-world utility. Furthermore, its recent expansion to global coverage and the
introduction of temporal embeddings represent a significant leap in its analytical power.


Limitations and Future Work: Future work will focus on three key areas. First, we aim to extend
the temporal look-back period beyond the current few months to better model long-term seasonal or
multi-year trends. Second, we plan to incorporate a wider array of privacy-preserving population
signals and push towards finer geographic and temporal granularities. Finally, our interpolation
evaluations, while promising, will be expanded to test against systematic data gaps that better reflect
real-world scenarios where outages may not be random.


4.3. Combining Earth AI Models: Predictive Applications

The consistent outperformance of combined core Earth AI models is a direct reflection of the com-
plementary and synergistic nature of these core Earth AI models. This enabled significant accuracy
gains seen in our cholera forecasting, FEMA risk prediction, and hurricane damage assessments. By
integrating diverse data modalities, the system develops a more holistic and robust understanding
of complex real-world phenomena than any single model could achieve on its own. This successful
integration validates that a compositional, multi-modal approach is a critical step toward unlocking a
deeper understanding of our planet.


Limitations and Future Work: While this paper highlights the effectiveness of combining special-
ized models, a significant future advancement would be to develop a single, unified meta-Earth model
to replace the current modality-specific foundation models. Such a model, trained concurrently on im-
agery, environmental data, and population signals, could create a shared, multi-modal representation
of the planet, leading to a more holistic understanding of the Earth’s systems. The primary technical
hurdle we would like to overcome in future work is the alignment of models operating at different
spatial and temporal granularities. For instance, our method for aggregating AlphaEarth’s 10-meter
embeddings to the census tract level can be improved. Furthermore, the combined model currently


                                                                                                           24

## Page 25

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



requires tuning for each new predictive variable, pointing to an opportunity for more generalized
fusion methods.


4.4. Geospatial Reasoning across Earth AI Models

Our agentic approach represents a significant step forward in making complex geospatial analysis
more accessible and scalable. It emulates the workflow of a human analyst—but at a far greater speed
and scale—by efficiently querying vast planetary datasets and performing on-the-fly analytics and
modeling. The Geospatial Reasoning agent coordinates multiple specialized models into a unified
system, and as our crisis-response benchmark shows, can deconstruct complex problems, delegate
tasks to specialized tools, and synthesize the intermediate results into coherent and insightful results.
This capability creates new opportunities for both specialists and non-specialists to engage with
complex geospatial data. Notably, our agent is based on Gemini, so has the same underlying reasoning
capabilities but is specifically optimized for geospatial analytics through the agent design, access to
geospatial tools and the prompting strategy. We attribute additional improvements in performance in
part to the agent having access to highly capable prediction models and task-specific datasets that
aren’t available to base LLMs, and partly due to mitigating variability caused by non-specialised data
discovery and retrieval.


Limitations and Future Work: It is important to acknowledge that agentic geospatial reasoning is a
rapidly evolving field. While the suite of tools and models presented here marks substantial progress,
there remains a vast landscape of additional capabilities to explore and we plan to continue expanding
the agent’s domain coverage and reasoning abilities in future work. While the results of both the Q&A
and the Crisis Response evaluation-sets are encouraging, we note that these domain-specific questions
are focused on the agent’s designed capabilities. This evaluation primarily validates our approach
for common retrieval and analysis tasks but does not yet sufficiently test the agent’s performance on
out-of-distribution queries or in scenarios where specialized tool orchestration fails. Furthermore,
while the crisis response case study is illustrative, a more comprehensive evaluation is needed due
to the limitations of a rubrics-only based approach (Appendix A.3.3). Crucially though, this work
provides a foundation on which to explore the limits of domain generalization and ultimately make
advances in the reliability of real-world problem-solving. In future work, we plan to develop a more
robust evaluation framework featuring a broader range of tasks, improved rubrics, and human expert
review.


5. Conclusion
In this work, we introduced Earth AI, a comprehensive approach designed to address the long-standing
challenge of analyzing complex and siloed geospatial data. We showcase through rigorous evaluations
state-of-the-art foundation models for Imagery, Population, and the Environment with a Gemini-
powered reasoning engine. Their true power of the models is unlocked through synergy, where
combining models yields significant accuracy gains in complex predictive tasks like disaster relief and
public health forecasting.
    The agentic reasoning layer successfully automates complex, multi-step analysis, making sophisti-
cated geospatial intelligence more accessible to non-expert users. The findings presented here strongly
suggest that the future of the field lies not in siloed models, but in integrated, multi-modal ecosystems
orchestrated by advanced AI.




                                                                                                           25

## Page 26

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Acknowledgement
On behalf of the authors, we would like to express our heartfelt gratitude to Yun Liu, Alex Boulouvalas,
Aliza Hoffman, David Fork, David Menasche, Deborah Cohen, Dong Sun, Ferran Alet, Gabriela Adler,
Gila Loike, Jeffrey Cardille, Jeremy Amez-Droz, Joel Conkling, Krishna Sapkota, Lambert Rosique,
Peter Battaglia, Prem Ramaswami, Roni Chernyak, Sam Roy, Yichen Zhou, Wojciech Sirko and the
AlphaEvolve team for their input to the manuscript.


References
M. Agarwal, M. Sun, C. Kamath, A. Muslim, P. Sarker, J. Paul, Pranav, and G. Prasad. General
 geospatial inference with a population dynamics foundation model, 2024.
S. Agrawal, M. A. Hassen, E. A. Brempong, B. Babenko, F. Zyda, O. Graham, D. Li, S. Merchant, S. H.
   Potes, T. Russell, D. Cheresnick, A. P. Kakkirala, S. Rasp, A. Hassidim, Y. Matias, N. Kalchbrenner,
   P. Gupta, J. Hickey, and A. Bell. An operational deep learning system for satellite-based high-
   resolution global nowcasting, 2025. URL https://arxiv.org/abs/2510.13050.
H. Akbari, D. Kondratyuk, Y. Cui, R. Hornung, H. Wang, and H. Adam. Alternating gradient descent
  and mixture-of-experts for integrated multimodal perception. Advances in Neural Information
  Processing Systems, 36:79142–79154, 2023.
A. Aktay, S. Bavadekar, G. Cossoul, J. Davis, D. Desfontaines, A. Fabrikant, E. Gabrilovich, K. Gadepalli,
  B. Gipson, M. Guevara, C. Kamath, M. Kansal, A. Lange, C. Mandayam, A. Oplinger, C. Pluntke,
  T. Roessler, A. Schlosberg, T. Shekel, S. Vispute, M. Vu, G. Wellenius, B. Williams, and R. J. Wilson.
  Google COVID-19 community mobility reports: Anonymization process description (version 1.1),
  2020. URL https://arxiv.org/abs/2004.04145.
F. Alet, I. Price, A. El-Kadi, D. Masters, T. R. Andersson, J. Stott, R. Lam, M. Willson, A. Sanchez-
   Gonzalez, and P. Battaglia. Skillful joint probabilistic weather forecasting from marginals, 2025.
M. Álvarez. Foundation models: Transforming the future of spatial analytics. CARTO Blog, June
 2025. Retrieved September 23, 2025, from https://carto.com/blog/foundation-model
 s-transforming-the-future-of-spatial-analytics.
M. Álvarez and L. García-Duarte. Supercharge your spatial models with Google PDFM in CARTO.
 CARTO Blog, June 2025. Retrieved September 23, 2025, from https://carto.com/blog/sup
  ercharge-your-spatial-models-with-google-pdfm-embeddings-in-carto-workf
  lows.
T. Ballard, G. Erinjippurath, M. Sierks, and P. Sousounis. Populous: A multimodal geospatial AI model
   for understanding the climate-driven insurance crisis in the US. In ICLR 2025 Workshop on Tackling
   Climate Change with Machine Learning, Singapore, 2025. [Paper presentation].
A. Barzilai, Y. Gigi, A. Helmy, V. Silverman, Y. Refael, B. Jaber, T. Shekel, G. Leifman, and G. Beryozkin.
  A recipe for improving remote sensing vlm zero shot generalization, 2025.
C. F. Brown, S. P. Brumby, B. Guzder-Williams, T. Birch, S. B. Hyde, J. Mazzariello, W. Czerwinski,
  V. J. Pasquarella, R. Haertel, S. Ilyushchenko, et al. Dynamic world, near real-time global 10 m
  land use land cover mapping. Scientific data, 9(1):251, 2022.
C. F. Brown, M. R. Kazmierski, V. J. Pasquarella, W. J. Rucklidge, M. Samsikova, C. Zhang, ..., and
  P. Kohli. AlphaEarth Foundations: An embedding field model for accurate and efficient global
  mapping from sparse label data, 2025.

                                                                                                           26

## Page 27

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



V. V. Cepeda, G. K. Nayak, and M. Shah. GeoCLIP: Clip-inspired alignment between locations and
   images for effective worldwide geo-localization. In Advances in Neural Information Processing
  Systems, volume 36, 2023.

X. Chen, X. Wang, S. Changpinyo, A. J. Piergiovanni, P. Padlewski, D. Salz, S. Goodman, A. Grycner,
  B. Mustafa, L. Beyer, et al. Pali: A jointly-scaled multilingual language-image model. arXiv preprint
  arXiv:2209.06794, 2022.

G. Cheng, J. Han, and X. Lu. Remote sensing image scene classification: Benchmark and state of the
  art. Proceedings of the IEEE, 105(10):1865–1883, Oct 2017. ISSN 1558-2256. doi: 10.1109/jproc.
  2017.2675998. URL http://dx.doi.org/10.1109/JPROC.2017.2675998.

Q. Cheng, H. Huang, Y. Xu, Y. Zhou, H. Li, and Z. Wang. NWPU-Captions Dataset and MLCA-Net for
  Remote Sensing Image Captioning. IEEE Transactions on Geoscience and Remote Sensing, 60:1–19,
  2022.

S. Choudhury, A. R. Kreidieh, I. Kuznetsov, and N. Arora. Towards a trajectory-powered foundation
   model of mobility. In Proceedings of the 3rd ACM SIGSPATIAL International Workshop on Spatial
   Big Data and AI for Industrial Applications, GeoIndustry ’24, pages 1–4, New York, NY, USA, 2024.
   Association for Computing Machinery. ISBN 9798400711459. doi: 10.1145/3681766.3699610.
   URL https://doi.org/10.1145/3681766.3699610.

G. Christie, N. Fendley, J. Wilson, and R. Mukherjee. Functional map of the world. In Proceedings of
  the IEEE Conference on Computer Vision and Pattern Recognition, pages 6172–6180, 2018.

Y. Cong, S. Khanna, C. Meng, P. Liu, E. Rozi, Y. He, M. Burke, D. B. Lobell, and S. Ermon. SatMAE:
   Pre-training transformers for temporal and multi-spectral satellite imagery. In Advances in Neural
   Information Processing Systems (NeurIPS), volume 35, pages 2030–2044, 2022.

M. Conserva, A. Wilson, C. Stanton, V. Batchu, and V. Gulshan. Mapping farmed landscapes from
 remote sensing. arXiv preprint arXiv:2506.13993, 2025.

C. Cook, A. Kreidieh, S. Vasserman, H. Allcott, N. Arora, F. van Sambeek, A. Tomkins, and E. Turkel.
  The short-run effects of congestion pricing in new york city. Technical Report w33584, National
  Bureau of Economic Research, June 2025.

A. Das, W. Kong, R. Sen, and Y. Zhou. A decoder-only foundation model for time-series forecasting,
  2024.

Data Commons. Data commons. https://datacommons.org, 2025a. Accessed: 2025-10-01.

Data Commons. Data commons model context protocol (mcp) server. [Computer software], 2025b.
  URL https://datacommons.org/mcp/.

B. Deng, S. Peng, K. Genova, G. Wetzstein, N. Snavely, L. Guibas, and T. Funkhouser. Visual chronicles:
   Using multimodal LLMs to analyze massive collections of images, 2025. URL https://arxiv.or
   g/abs/2504.08727.
A. Dhakal, A. Ahmad, S. Khanal, S. Sastry, H. Kerner, and N. Jacobs. Sat2Cap: Mapping fine-grained
  textual descriptions from satellite images. In Proceedings of the IEEE/CVF Conference on Computer
  Vision and Pattern Recognition Workshops (CVPRW), pages 533–542, 2024.

M. L. Dihan, M. T. Hassan, M. T. Parvez, M. M. Hasan, M. A. Alam, M. A. Cheema, and M. R. Parvez.
 Mapeval: A map-based evaluation of geo-spatial reasoning in foundation models, 2025.


                                                                                                           27

## Page 28

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



I. Dimitrovski, V. Spasev, and I. Kitanovski. Deep multimodal fusion for semantic segmentation of
   remote sensing earth. In ICT Innovations 2024. TechConvergence: AI, Business, and Startup Synergy:
   16th International Conference, 2024, Proceedings, volume 2436, page 106. Springer Nature, 2025.

C. Donlon, B. Berruti, A. Buongiorno, M.-H. Ferreira, P. Féménias, J. Frerick, P. Goryl, H. Griesfeller,
  M. R. Drinkwater, B. Bailleul, et al. The global monitoring for environment and security (GMES)
  sentinel-3 mission. Remote sensing of Environment, 120:37–57, 2012.

M. Drusch, U. Del Bello, S. Carlier, O. Colin, V. Fernandez, F. Gascon, B. Hoersch, C. Isola, P. Laberinti,
  P. Martimort, et al. Sentinel-2: ESA’s optical high-resolution mission for GMES operational services.
  Remote sensing of Environment, 120:25–36, 2012.

R. Dua, N. Saxena, A. Agarwal, A. Wilson, G. Singh, H. Tran, I. Deshpande, A. Kaur, G. Aggarwal,
  C. Nath, A. Basu, V. Batchu, S. Holla, B. Kurle, O. Missura, R. Aggarwal, S. Garg, N. Shah, A. Singh,
  D. Tewari, A. Dondzik, B. Adsul, M. Sohoni, A. R. Praveen, A. Dangi, L. Kadivar, E. Abhishek,
  N. Sudhansu, K. Hattekar, S. Datar, M. K. Chaithanya, A. R. Reddy, A. Kumar, B. L. Tirumala,
  and A. Talekar. Agricultural landscape understanding at country-scale, 2024. URL https:
  //arxiv.org/abs/2411.05359v1.
K. El Khoury, N. Audebert, and S. AK. Enhancing remote sensing Vision-Language models for Zero-Shot
   scene classification. In ICASSP 2024-2024 IEEE International Conference on Acoustics, Speech and
  Signal Processing (ICASSP), pages 2026–2030. IEEE, 2024.

European Commission, Eurostat. Population density by NUTS 3 region. [Data set], 2024. URL
  https://ec.europa.eu/eurostat/databrowser/view/DEMO_R_DENS/default/table
  ?lang=en.
Federal Emergency Management Agency. National risk index technical documentation (version 1.19).
  Technical report, U.S. Department of Homeland Security, 2025. URL https://www.fema.gov/s
  ites/default/files/documents/fema_national-risk-index_technical-documen
  tation.pdf.
A. Garioud, N. Gonthier, L. Landrieu, A. De Wit, M. Valette, M. Poupée, S. Giordano, et al. FLAIR: a
  country-scale land cover semantic segmentation dataset from multi-source optical imagery. Advances
  in Neural Information Processing Systems, 36:16456–16482, 2023.

Google. Agent development kit (adk), 2025a. URL https://google.github.io/adk-docs/.

Google. Google maps platform air quality api. https://developers.google.com/maps/docum
  entation/air-quality, 2025b. Accessed: 2025-10-03.
Google. Google maps platform places api. https://developers.google.com/maps/documen
  tation/places/web-service/overview, 2025c. Accessed: 2025-10-03.
Google. Google maps platform places aggregate api. https://developers.google.com/maps
 /documentation/places, 2025d. Accessed: 2025-10-03.
Google. Google maps platform weather api. https://developers.google.com/maps/docum
  entation/weather, 2025e. Accessed: 2025-10-03.
Google. Weather lab. https://deepmind.google.com/science/weatherlab, 2025f. Accessed:
  2025-10-03.




                                                                                                           28

## Page 29

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



N. Gorelick, M. Hancher, M. Dixon, S. Ilyushchenko, D. Thau, and R. Moore. Google earth engine:
  Planetary-scale geospatial analysis for everyone. Remote Sensing of Environment, 202:18–27, 2017.
  doi: 10.1016/j.rse.2017.06.031.

R. Goroshin, A. Wilson, A. Lamb, B. Peng, B. Ewonus, C. Ratsch, J. Raisher, M. Leung, M. Burq,
  T. Colthurst, et al. Estimating residential solar potential using aerial data. arXiv preprint
  arXiv:2306.13564, 2023.

J. Haddad, N. Tur, D. Veikherman, E. Buchnik, S. Ferster, T. Kalvari, D. Karliner, O. Litov, A. Zagoury,
   O. Rottenstreich, D. Emanuel, and A. Hassidim. Quantitative approach for coordination, at scale, of
   signalized intersection pairs. In 2024 European Control Conference (ECC), pages 1881–1888, 2024.
   doi: 10.23919/ECC64448.2024.10591202.

K. He, X. Chen, S. Xie, Y. Li, P. Dollár, and R. Girshick. Masked autoencoders are scalable vision
  learners. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages
  16000–16009, 2022.

H. Hersbach, B. Bell, P. Berrisford, S. Hirahara, A. Horányi, J. Muñoz-Sabater, J. Nicolas, C. Peubey,
  R. Radu, D. Schepers, et al. The ERA5 global reanalysis. Quarterly Journal of the Royal Meteorological
  Society, 146(730):1999–2049, 2020. doi: 10.1002/qj.3803.

H. S. Iyer, S. Karasaki, L. Yi, Y. Hswen, P. James, and T. VoPham. Harnessing geospatial artificial
  intelligence (geoai) for environmental epidemiology: A narrative review. Current Environmental
  Health Reports, 12(1):34, 2025.

P. Jain, D. Ienco, R. Interdonato, T. Berchoux, and D. Marcos. SenCLIP: Enhancing Zero-Shot Land-
   Use mapping for Sentinel-2 with Ground-Level prompting. In Proceedings of the IEEE/CVF Winter
   Conference on Applications of Computer Vision (WACV), 2025.

J. Jakubik, S. Roy, C. E. Phillips, P. Fraccaro, D. Godwin, B. Zadrozny, D. Szwarcman, C. Gomes,
   G. Nyirjesy, B. Edwards, et al. Foundation models for generalist geospatial artificial intelligence.
   arXiv preprint arXiv:2310.18660, 2023. doi: 10.48550/arXiv.2310.18660.

J. Jakubik, S. Roy, C. E. Phillips, P. Fraccaro, D. Godwin, B. Zadrozny, D. Szwarcman, C. Gomes,
   G. Nyirjesy, B. Edwards, D. Kimura, N. Simumba, L. Chu, S. K. Mukkavilli, R. Ganti, A. Taneja,
   S. Chatterjee, S. Mansour, and others. Prithvi-100M: A large-scale foundation model for remote
   sensing. arXiv preprint arXiv:2405.01426, 2024.

P. L. Jeune and A. Mokraoui. Rethinking intersection over union for small object detection in few-shot
   regime, 2023. URL https://arxiv.org/abs/2307.09562.

C.-H. Kao, W. Zhao, S. Revankar, S. Speas, S. Bhagat, R. Datta, X. Chen, Y.-G. Park, S. Wang, M. Singh,
  et al. Towards LLM agents for earth observation, 2025.

S. Khanna, M. Irgau, D. B. Lobell, and S. Ermon. Explora: Parameter-efficient extended pre-training
   to adapt vision transformers under domain shifts. arXiv preprint arXiv:2406.10973, 2024.

K. Klemmer, E. Rolf, C. Robinson, L. Mackey, and M. Rußwurm. Satclip: Global, general-purpose
  location embeddings with satellite imagery. In Proceedings of the AAAI Conference on Artificial
  Intelligence, volume 39, pages 4347–4355, 2025. doi: 10.1609/aaai.v39i4.32457.

D. Kochkov, J. Yuval, I. Langmore, L. Peng, S. Soyer, S. Adsera, and others. Neural general circulation
  models for weather and climate. Nature, 632(8027):1060–1066, 2024. doi: 10.1038/s41586-024
  -07744-y.

                                                                                                           29

## Page 30

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



K. Kuckreja, M. S. Danish, M. Naseer, A. Das, S. Khan, and F. S. Khan. Geochat: Grounded large
  vision-language model for remote sensing. In Proceedings of the IEEE/CVF Conference on Computer
  Vision and Pattern Recognition, pages 27831–27840, 2024.

W. Kuo, A. Piergiovanni, D. Kim, X. Luo, B. Caine, W. Li, A. Ogale, L. Zhou, A. Dai, Z. Chen, et al. Mam-
  mut: A simple architecture for joint learning for multimodal tasks. arXiv preprint arXiv:2303.16839,
 2023.

R. Lam, A. Sanchez-Gonzalez, M. Willson, P. Wirnsberger, M. Fortunato, F. Alet, S. Soyer, S. Adsera,
  et al. Learning skillful medium-range global weather forecasting. Science, 382(6677):1416–1421,
  2023. doi: 10.1126/science.adi2336.

C. W. Landsea and J. L. Franklin. Atlantic hurricane database uncertainty and presentation of a new
  database format. Monthly Weather Review, 141(10):3576–3592, 2013.

J. Lee, J. Z. Xu, K. Sohn, W. Lu, D. Berthelot, I. Gur, P. Khaitan, K. Koupparis, B. Kowatsch, et al.
   Assessing post-disaster damage from satellite imagery using semi-supervised learning techniques.
   arXiv preprint arXiv:2011.14004, 2020.

P. Li, F. Liu, L. Wang, and Q. Wu. RS-CLIP: Zero shot remote sensing scene classification via contrastive
   vision-language supervision. International Journal of Applied Earth Observation and Geoinformation,
   124:103497, 2023a.

X. Li, C. Wen, Y. Hu, and N. Zhou. RS-CLIP: Zero shot remote sensing scene classification via
  contrastive vision-language supervision. International Journal of Applied Earth Observation and
  Geoinformation, 124:103497, 2023b.

C.-Y. Lin. ROUGE: A package for automatic evaluation of summaries. In Text Summarization Branches
  Out, pages 74–81, Barcelona, Spain, July 2004. Association for Computational Linguistics. URL
  https://aclanthology.org/W04-1013.
D. C. Liu, S. K.C., M. Kuffer, N. König, and H. Chen. RemoteCLIP: A vision-language foundation model
  for remote sensing. IEEE Transactions on Geoscience and Remote Sensing, 62:1–15, 2024.

X. Lu, B. Wang, X. Zheng, and X. Li. Exploring models and data for remote sensing image caption
  generation. IEEE Transactions on Geoscience and Remote Sensing, 56(4):2183–2195, 2017.

P. Lynch. The origins of computer weather prediction and climate modeling. Journal of Computational
   Physics, 227(7):3431–3444, 2008. doi: 10.1016/j.jcp.2007.02.034.

G. Mai, W. Huang, J. Sun, S. Song, D. Mishra, N. Liu, S. Gao, T. Liu, G. Cong, Y. Hu, et al. On the
  opportunities and challenges of foundation models for geoai (vision paper). ACM Transactions on
  Spatial Algorithms and Systems, 10(2):1–46, 2024.

Y. Matias. Real-time tracking of wildfire boundaries using satellite imagery. Google Research Blog,
   July 2021. URL https://research.google/blog/real-time-tracking-of-wildfir
   e-boundaries-using-satellite-imagery/. Accessed: 2025-10-03.
M. Minderer, A. Gritsenko, and N. Houlsby. Scaling open-vocabulary object detection. NeurIPS, 2023.

D. Muhtar, Z. Li, F. Gu, X. Zhang, and P. Xiao. LHRS-bot: Empowering remote sensing with VGI-
  enhanced large multimodal language model. In European Conference on Computer Vision, pages
  440–457. Springer, 2024.



                                                                                                           30

## Page 31

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



J. Muñoz-Sabater, E. Dutra, A. Agustí-Panareda, C. Albergel, G. Arduini, G. Balsamo, et al. ERA5-Land:
   A state-of-the-art global reanalysis dataset for land applications. Earth System Science Data, 13(9):
   4349–4383, 2021. doi: 10.5194/essd-13-4349-2021.

G. Nearing, D. Cohen, V. Dube, M. Gauch, O. Gilon, S. Harrigan, Z. Kliot, A. Kumar, A. Metzger, and
  others. Global prediction of extreme floods in ungauged watersheds. Nature, 627(8004):559–563,
  2024. doi: 10.1038/s41586-024-07142-2.

S. Nevo, E. Morin, A. Gerzi Rosenthal, A. Metzger, C. Barshai, D. Weitzner, D. Voloshin, Y. Shavitt, and
   Y. Matias. Flood forecasting with machine learning models in an operational framework. Hydrology
   and Earth System Sciences, 26(15):4013–4032, 2022. doi: 10.5194/hess-26-4013-2022.

M. Oquab, T. Darcet, T. Moutakanni, H. Vo, M. Szafraniec, V. Khalidov, P. Fernandez, D. Haziza,
 F. Massa, A. El-Nouby, et al. Dinov2: Learning robust visual features without supervision. arXiv
 preprint arXiv:2304.07193, 2023.

J. Pan, M. Ma, Q. Ma, C. Bai, and S. Chen. PIR: Remote sensing image-text retrieval with prior
   instruction representation learning. arXiv preprint arXiv:2405.10160, 2024.

I. Price, A. Sanchez-Gonzalez, F. Alet, A. El-Kadi, D. Masters, T. R. Andersson, J. Stott, R. Lam,
   M. Willson, and P. Battaglia. Probabilistic weather forecasting with machine learning. Nature, 637
   (8028):84–90, 2025. doi: 10.1038/s41586-024-08252-9.

B. Qu, X. Li, D. Tao, and X. Lu. Deep semantic understanding of high resolution remote sensing
  image. In 2016 International conference on computer, information and telecommunication systems
  (Cits), pages 1–5. IEEE, 2016.

M. Rahnemoonfar, T. Chowdhury, A. Sarkar, D. Varshney, M. Yari, and R. R. Murphy. Floodnet: A high
  resolution aerial imagery dataset for post flood scene understanding. IEEE Access, 9:89644–89654,
 2021.

Y. Refael, A. Aides, A. Barzilai, G. Leifman, G. Beryozkin, V. Silverman, B. Jaber, and T. Shekel. On-
   the-fly ovd adaptation with flame: Few-shot localization via active marginal-samples exploration,
   2025. URL https://arxiv.org/abs/2510.17670.

C. Rupprecht, R. Interdonato, A. Toker, N. Bountos, G. Mateo-García, K. Klemmer, X. Zhu, and
  D. Ienco. TerraMind: Large-scale generative multimodality for earth observation. arXiv preprint
  arXiv:2504.11171, 2025.

Z. Shao, K. Yang, and W. Zhou. Performance evaluation of single-label and multi-label remote sensing
   image retrieval using a dense labeling dataset. Remote Sensing, 10(6), 2018. ISSN 2072-4292. doi:
  10.3390/rs10060964. URL https://www.mdpi.com/2072-4292/10/6/964.

Z. Shao, W. Zhou, X. Deng, M. Zhang, and Q. Cheng. Multilabel remote sensing image retrieval based
   on fully convolutional network. IEEE Journal of Selected Topics in Applied Earth Observations and
   Remote Sensing, 13:318–328, 2020.

M. J. Sims, S. Coste, M. J. Macander, S. Fick, M. Leal, J. G. P. Gamarra, P. Jantz, J. Gali, and others.
 Global drivers of forest loss at 1 km resolution. Environmental Research Letters, 18(9):094038,
 2023. doi: 10.1088/1748-9326/add606.

A. Singhal. Introducing the Knowledge Graph: things, not strings. Official Google Blog, May 2012.
  URL https://blog.google/products/search/introducing-knowledge-graph-thing
  s-not/.

                                                                                                           31

## Page 32

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



W. Sirko, S. Kashubin, M. Ritter, A. Annkah, Y. S. E. Bouchareb, Y. Dauphin, D. Keysers, M. Neumann,
  M. Cisse, and J. Quinn. Continental-scale building detection from high resolution satellite imagery,
 2021. URL https://arxiv.org/abs/2107.12283v2.

W. Sirko, E. A. Brempong, J. T. C. Marcos, A. Annkah, A. Korme, M. A. Hassen, K. Sapkota, T. Shekel,
 A. Diack, S. Nevo, J. Hickey, and J. Quinn. High-resolution building and road detection from
  Sentinel-2, 2024. URL https://arxiv.org/abs/2310.11622v3.

M. Tschannen, A. Gritsenko, X. Wang, M. F. Naeem, I. Alabdulmohsin, N. Parthasarathy, T. Evans,
 L. Beyer, Y. Xia, B. Mustafa, et al. Siglip 2: Multilingual vision-language encoders with improved
 semantic understanding, localization, and dense features. arXiv preprint arXiv:2502.14786, 2025.

A. Van Etten, D. Hogan, J. M. Manso, J. Shermeyer, N. Weir, and R. Lewis. The multi-temporal urban
  development SpaceNet dataset. In Proceedings of the IEEE/CVF Conference on Computer Vision and
  Pattern Recognition, pages 6398–6407, 2021.

V. Vivanco Cepeda, G. K. Nayak, and M. Shah. GeoCLIP: Clip-inspired alignment between locations and
   images for effective worldwide Geo-localization. In Proceedings of the IEEE/CVF Winter Conference
   on Applications of Computer Vision (WACV), pages 5550–5560, 2024.

D. Wang, J. Zhang, M. Xu, L. Liu, D. Wang, E. Gao, C. Han, H. Guo, B. Du, D. Tao, et al. MTP:
  Advancing remote sensing foundation model via multitask pretraining. IEEE Journal of Selected
  Topics in Applied Earth Observations and Remote Sensing, 17:11632–11654, 2024.

X. Wang, I. Alabdulmohsin, D. Salz, Z. Li, K. Rong, and X. Zhai. Scaling pre-training to one hundred
  billion data for vision language models. arXiv preprint arXiv:2502.07617, 2025.

Z. Wang, R. Prabha, T. Huang, J. Wu, and R. Rajagopal. SkyScript: A large and semantically diverse
  Vision-Language dataset for remote sensing, 2023. URL https://arxiv.org/abs/2312.12856.

D. J. Weiss, A. Nelson, C. A. Vargas-Ruiz, P. W. Gething, and S. I. Hay. Global maps of travel time to
  healthcare facilities. Nature Medicine, 26(11):1835–1838, 2020. doi: 10.1038/s41591-020-1059-1.

G. A. Wellenius, S. Vispute, V. Espinosa, A. Fabrikant, T.-W. Tsai, L. A. Celi, M. Csete, and J. S.
  Brownstein. Impacts of social distancing policies on mobility and COVID-19 case growth in the US.
  Nature Communications, 12(1):3118, 2021. doi: 10.1038/s41467-021-23404-5.

G.-S. Xia, J. Hu, F. Hu, B. Shi, X. Bai, Y. Zhong, L. Zhang, and X. Lu. AID: A benchmark data set for
  performance evaluation of aerial scene classification. IEEE Transactions on Geoscience and Remote
  Sensing, 55(7):3965–3981, 2017.

G.-S. Xia, X. Bai, J. Ding, Z. Zhu, S. Belongie, J. Luo, M. Datcu, M. Pelillo, and L. Zhang. DOTA: A
  large-scale dataset for object detection in aerial images. In Proceedings of the IEEE Conference on
  Computer Vision and Pattern Recognition (CVPR), pages 3974–3983, 2018.

Yale School of Public Health. PopHIVE: Population health information and visualization exchange.
  https://www.pophive.org, 2025. Accessed: 2025-10-16.
S. Yerramilli, N. Pande, R. Grover, and J. S. Tamarapalli. Geochain: Multimodal chain-of-thought for
   geographic reasoning. arXiv preprint arXiv:2506.00785, 2025.

Z. Yuan, W. Zhang, K. Fu, X. Li, C. Deng, H. Wang, and X. Sun. Exploring a fine-grained multiscale
   method for cross-modal remote sensing image retrieval. arXiv preprint arXiv:2204.09868, 2022.



                                                                                                           32

## Page 33

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Y. Zhan, Z. Xiong, and Y. Yuan. RSVG: Exploring data and models for visual grounding on remote
   sensing data. IEEE Transactions on Geoscience and Remote Sensing, 61:1–13, 2023.

C. Zhang, Y. Li, N. Arora, D. Pierce, and C. Osorio. Traffic simulations: Multi-city calibration
  of metropolitan highway networks. In 2024 IEEE 27th International Conference on Intelligent
  Transportation Systems (ITSC), pages 3046–3051, 2024a. doi: 10.1109/ITSC58415.2024.10920174.

Z. Zhang, T. Zhao, Y. Guo, and J. Yin. RS5M and GeoRSCLIP: A large-scale vision-language dataset
   and a vision-language model for remote sensing. IEEE Transactions on Geoscience and Remote
  Sensing, 62:1–13, 2024b.

Z. Zhang, T. Zhao, Y. Guo, and J. Yin. Rs5m and georsclip: A large scale vision-language dataset
  and a large vision-language model for remote sensing. IEEE Transactions on Geoscience and Remote
  Sensing, 2024c.

X. X. Zhu, Z. Xiong, Y. Wang, A. J. Stewart, K. Heidler, Y. Wang, Z. Yuan, T. Dujardin, Q. Xu,
  and Y. Shi. On the foundations of earth and climate foundation models, 2024. URL https:
  //arxiv.org/abs/2405.04285.


A. Detailed Methods

A.1. Earth AI Models

A.1.1. Remote Sensing Foundations

Vision Language Model (VLM) Foundation models in remote sensing (RS) have largely adapted
the CLIP architecture. One branch focuses on geographic context, with GeoCLIP (Vivanco Cepeda
et al., 2024) based on geolocated personal photography and SatCLIP (Klemmer et al., 2025) aligning
satellite imagery with GPS coordinates. Other methods bridge the cross-view gap: SenClip (Jain
et al., 2025) and Sat2Cap (Dhakal et al., 2024) link overhead imagery to corresponding ground-level
photos and their semantics.
    Another larger branch trains on explicit image-text pairs which includes RSClip (Li et al., 2023a),
RemoteClip (Liu et al., 2024), GeoRSclip (Zhang et al., 2024b) and RSTransCLIP (El Khoury et al.,
2024). We continue this line of works and introduce a method for creating a unique remote sensing
vision-language dataset to address the absence of rich textual descriptions in remote sensing (RS)
images and the scarcity of labeled data. This dataset is then used to train a compact yet robust VLM
for remote sensing, designed with the potential to run efficiently on resource-constrained devices
using a 400M parameter image encoder. We leverage two pre-trained foundation VLMs, MaMMUT
(Kuo et al., 2023) and SigLIP2 (Tschannen et al., 2025) with text encoders of 400M parameters.
    Our training dataset is composed of three parts: RS-Landmarks, RS-WebLI and RS-Global. The
RS-Landmarks dataset consists of 18 million images with high-quality textual descriptions generated
with Gemini 1.5 Pro. Initially, the satellite and aerial images are aligned with locations and footprints
of places and landmarks extracted from Google Maps, found within the associated images. We feed
this information, alongside with the image, to the Gemini model, and use a tailored, curated prompt
to generate concise captions for each image. This process yields high-quality and informative captions,
describing a diverse set of object categories.
    The RS-WebLI dataset consists of aerial and satellite imagery taken from the WebLI dataset (Chen
et al., 2022). We generated RS-WebLI by training aerial and overhead classifiers and thereafter
using the classifiers to filter the WebLI dataset. First, we manually classified several hundred RS

                                                                                                           33

## Page 34

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



images in the WebLI dataset, using a simple caption heuristic and manual inspection of the dataset.
Second, using the manually labeled sample, we trained an image classifier for remote sensing images
and generated a dataset consisting of 40K images. Third, we harnessed the capabilities of crowd
computing and initiated a labeling task wherein participants classified images as overhead aerial
or satellite imagery, angled aerial imagery, or none of the above. The results were combined with
random negatives, yielding a 60K labeled dataset. Lastly, using this larger dataset, we trained new
aerial and overhead classifiers and applied them across the entirety of WebLI, filtering the data of
which we chose 3 million clean images, creating the RS-WebLI dataset. We then applied the same
method on the new 100 billion images WebLI dataset (Wang et al., 2025) to generate a significantly
larger variant of RS-WebLI.
   The RS-Global dataset consists of 30M aerial and satellite images collected in the native sensor
resolution, varying from 10cm to 10m. The data covers all the land area on earth, excluding the
poles and remote islands. It is biased to favour human activity, such as urban and agricultural areas.
The imagery was collected from 2003 until 2022, with more weights towards newer images. Each
image was then enriched with high-quality textual descriptions generated with Gemini 1.5 Pro. The
RS-Global dataset complements the other datasets with a regionally diverse and balanced imagery.
   The RS-Landmarks and smaller RS-WebLI datasets were used to fine-tune the RS-MaMMUT model.
The larger RS-WebLI variant, RS-Landmarks and RS-Global were used to train RS-SigLIP2.


Open-Vocabulary Object Detection (OVD) Recent advancements in large-scale vision-language
models have catalyzed a paradigm shift in computer vision, giving rise to Open-Vocabulary Object
Detection (OVD). This approach, which allows detectors to identify objects described by arbitrary
natural language text, offers unprecedented flexibility compared to traditional detectors limited to
predefined categories. This is particularly transformative for remote sensing (RS), where cataloging
every possible class is intractable.
    Our OVD architecture is based on the OWL-ViT v2 (Minderer et al., 2023) model, which repre-
sents the state-of-the-art in this field. A key advantage of this model is its use of two independent
transformers for text and image processing. This architectural design allows for the pre-caching of
image embeddings, which enables an efficient retrieval setup.
   The training dataset is composed of two parts. The RS-WebLI is enriched with pseudo-annotated
bounding boxes generated using an object detection model, OWL-ViT, which identifies objects based
on either the image’s alt text or a predefined set of labels. Only bounding boxes exceeding a certain
confidence threshold are included. The second dataset is a Google internal object detection dataset,
which includes a collection of 67,000 aerial images annotated for remote sensing object detection.
The dataset contains over 3.5 million labeled instances across 34 object categories.
    Our training strategy utilizes the pre-trained OWL-ViT v2 checkpoint. We apply a “cooldown”
fine-tuning protocol characterized by a linear decay of the learning rate. The model is first fine-tuned
on the RS-WebLI dataset for 2 epochs. Following this, the fine-tuning continues for 32 additional
epochs on the Google internal object detection dataset, using the same learning rate cooldown
schedule.


Few-shot Object Detection The Few-shot Retrieval in remote sensing images can significantly
improve the performance and address the limitations of zero-shot object detection models when
dealing with the ambiguity of natural language queries. The core idea is a cascaded architecture that
combines a powerful pre-trained OVD model with a lightweight few-shot classifier.



                                                                                                           34

## Page 35

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



    We use FLAME (Refael et al., 2025), a one-step active learning strategy designed for efficient,
real-time adaptation of a zero-shot OVD model to new target classes with minimal human input. This
approach prioritizes selecting the most informative samples for training.
   First, Uncertainty-based Filtering identifies ambiguous samples by analyzing the density distri-
bution of object embeddings. These embeddings are created by combining image features with a
user’s text query, and their dimensionality is reduced for efficient analysis. Samples located on the
low-density ‘margins’ of the distribution’s core are identified as uncertain candidates.
    Second, Diversity Sampling refines this selection. It uses k-means clustering to group the un-
certain candidates and then selects the most representative sample—the one closest to its cluster’s
center—from each group. This ensures the final, small subset of samples for user annotation is not
only uncertain but also diverse and highly informative.


Pre-training Backbone Foundation Model While many remote sensing foundation models focus
on vision-language alignment, a distinct class of models emphasizes self-supervised learning directly
from visual data. SatMAE (Cong et al., 2022) and Prithvi (Jakubik et al., 2024) focus on pretraining
a model specialized on Sentinel-2 satellite imagery, TerraMind (Rupprecht et al., 2025) focus on
multimodality, etc.
    We continue this line of work and present a recipe for pre-training vision only foundation models
for remote sensing utilizing self-supervised employing reconstruction-based self-supervised learning
methods.
    We use an image-only variant of the RS-Global dataset, while scaling it from 30M to 300M images.
The images are randomly cropped and resized during training, resulting in a continuous variable
resolution, from 10cm up to 10m.
    To develop a robust remote sensing foundation model backbone, we adopt a two-stage training
strategy. In the first stage, we employ Masked Autoencoder (MAE) pretraining (He et al., 2022) on
the 300M images dataset. This self-supervised learning method forces the encoder to reconstruct
masked image patches, enabling the model to capture low-level spectral patterns as well as higher-
level spatial structures unique to remote sensing data. While MAE provides strong general-purpose
representations, it is limited in task-specific adaptability. To address this, we introduce a second stage
of multi-task pretraining (MTP) that jointly optimizes three supervised objectives: scene classification,
semantic segmentation, and object detection. This stage enriches the encoder with task-aware
features and enhances its robustness to diverse downstream applications. We implement MTP using
Alternating Gradient Descent (Akbari et al., 2023), where the training alternates between tasks rather
than combining them in a single gradient step. This strategy mitigates task interference, allowing
different task experts to specialize while still contributing to a unified representation. As a result,
the backbone learns features that are more robust, generalizable, and transferable to both seen and
unseen downstream tasks across the RS domain. For the MTP we employ Google internal labeled
datasets for classification, segmentation and detection.

A.1.2. Population Dynamics Foundations

The Population Dynamics Foundations model is constructed as described in (Agarwal et al., 2024)
with two notable differences. First, for the global version of the embeddings, when aggregating the
Search Trends portion of the embedding, instead of using the counts of the top queries, we now use
the counts of the top Knowledge Graph (Singhal, 2012) entities that appear in the Search Trends. For
example, the queries “taylor swift boyfriend” and “kc tight end” would both map to the Knowledge


                                                                                                           35

## Page 36

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Graph entity “Travis Kelce”. Performing this mapping increases the ability of the Search Trends signal
to capture patterns across languages and countries and has the added benefit of enhancing privacy.
This further enhances the privacy guarantees of the embeddings by mapping many more trends to
broader categories and it enables us to connect these representations across Search Trends that might
differ in language or more subtle country specific characteristics.
    This aggregation was done using search data from October 2023. For each postal code (or similarly
sized region in countries where postal boundaries are not available), we computed the frequencies of
the top 500 Knowledge Graph entities that were searched at least 20 times. We then ranked all the
obtained entities by their global popularity by counting the total number of regions they appeared in
across 17 countries: Australia, Belgium, Brazil, Canada, France, Germany, India, Italy, Japan, Mexico,
Netherlands, Nigeria, Portugal, Spain, Switzerland, United Kingdom, United States. The top 1000
most popular entities are retained as the feature vocabulary for our model. The least popular entity
in the vocabulary appeared in searches in over 9,000 regions.
    We had previously released an experimental static version of these embeddings for the contiguous
United States, described in (Agarwal et al., 2024). We also release code recipes to easily integrate
the embeddings for a wide range of use cases.2 Furthermore, non-US static embeddings have been
made available to research partners to evaluate performance and utility in public health tasks, like
epidemiological modeling.
    Second, we have now created a temporal version of the Population Dynamics Foundations embed-
dings. The initial version contains an embedding per month starting in July, 2023 up to the present.
Each embedding is created in the same manner as the static Population Dynamics Foundations
embedding, only with signals restricted to the given month. We computed a common vocabulary
across all time points and geographic regions for the Search Trends data. Note that the temporal
embeddings used in this report did not use the Knowledge Graph mapping used for the global version
of the embeddings.


Experimental Labels Our original Population Dynamics Foundations benchmark (Agarwal et al.,
2024) used the following target variables from Google Data Commons and Google Earth Engine at
the postal code and county level from 2022.

   • 21 Health: High Cholesterol, Physical Health Not Good, Stroke, Binge Drinking, Physical
     Inactivity, Received Annual Checkup, Cancer (Excl. Skin Cancer), Diabetes, Mental Health Not
     Good, Coronary Heart Disease, High Blood Pressure, Received Cholesterol Screening, Received
     Dental Visit, Asthma, Chronic Kidney Disease, Arthritis, Chronic Obstructive Pulmonary Disease,
     High Blood Pressure (Medicated), Obesity, Sleep Less Than 7 Hours, and Smoking
   • 6 Socioeconomic: Median Income Household, Median Home Value, Night Lights, Population
     Density, Unemployment, and Poverty
   • 2 Environmental: Tree Cover and Elevation

    The global embeddings in this work used four target variables from Google Earth Engine that
overlap with our original set including Night Lights, Population Density, Unemployment, and Poverty.
For the experiment training on a subset of European countries and evaluating on a held out country
we used Nomenclature of Territorial Units for Statistics level 3 (NUTS 3) data (European Commission,
Eurostat, 2024). These labels included GDP per capita, Death rate, and Fertility rate. We used a
Eurostat correspondence table3 to map our postal code level embeddings to NUTS 3 level for modeling
  2 https://github.com/google-research/population-dynamics
  3 https://ec.europa.eu/eurostat/web/nuts/correspondence-tables




                                                                                                           36

## Page 37

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



these labels.
    For our temporal embedding analysis over time we used RSV, flu, and COVID emergency depart-
ment visits datasets from the Population Health Information and Visualization Exchange (PopHIVE)
(Yale School of Public Health, 2025). This dataset contained weekly emergency department visits
data at the county level that we aggregated to monthly.


A.2. Combining Earth AI Models: Predictive Applications

A.2.1. FEMA Risk Scores and CDC Health Statistics with Population Dynamics Foundations +
       AlphaEarth Foundations

Leveraging the pretrained embeddings from AlphaEarth and Population Dynamics Foundations, we
establish a simple framework to use embeddings as input features to predict any variable at the census
tract level. This includes:

  1. Aggregating AlphaEarth embeddings at the census tract level. The AlphaEarth embeddings
     are available in Google Earth Engine as a yearly image collection with 64 bands per image, at
     10m resolution. We selected the image from 2023 and converted each band into 10 features per
     census tract, for a total of 640 features per tract. The 10 features are derived as a fixed-sized
     histogram of the image band values.
  2. Deriving Population Dynamics Foundations embeddings at the census tract level. The
     Population Dynamics Foundations embeddings are natively at the US postal code level. We
     converted them to census tract level features via area-weighted averaging, based on 2020 land
     area overlap data from census.gov.
  3. Using gradient boosting decision trees to predict the target variables of interest, such as
     the FEMA NRI risk scores, given the input embeddings.

    The results above are modeled with gradient-boosted decision trees with a fixed set of hyperparam-
eters, suggesting that a simple modeling setup can benefit from the gains of combining embeddings
without tuning to each individual label.

A.2.2. Disaster Relief with Google’s Experimental Cyclones Forecast

Bellwether developed a model which predicts damage caused by hurricane winds. Specifically,
the model classifies if buildings will be damaged or not given the underlying weather and build
environment conditions.


Data: We use a dataset containing over 1.5 million data points consisting of tens of thousands of
residential and commercial properties across the United States. The dataset spans 6 years (2017-2022)
and 22 hurricane events. It contains labels of damage/no damage and property-level information
(e.g., building material, roof type). Six of the most recent events are held out for validation and
testing. Data splits are designed such that distributions of important features (e.g. wind speeds) are
relatively similar across training, validation, and testing. We supplement this data with hurricane
information (e.g. track path, minimum pressure, max wind speed) from HURDAT2 (Landsea and
Franklin, 2013), local environmental insights (e.g. building height from Google’s Open Buildings
dataset, and Google’s Population Dynamics Foundations embeddings), and Google’s Experimental
Cyclone model for hurricane track and wind speed forecast.



                                                                                                           37

## Page 38

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Training: We trained a gradient boosted decision tree model on this data. Performance metrics
on the held out test set are displayed below. Predicting hurricane damage is made difficult by heavy
class imbalance. Achieving high accuracy (96% in our case) overall is not difficult due to the fact that
the overwhelming majority of buildings in a given dataset will usually remain undamaged. Notably,
the important metrics are the recall, precision, and F1 score of the minority damaged building class
(respectively 0.6, 0.57, and 0.59 in our model).

Table 13 | Performance metrics (Recall, Precision and F1 score) per class on a held out test set. These
are computed for model predictions using observed hurricane tracks from HURDAT2.

                                                              Recall     Precision     F1 score
                      Class 0: Undamaged Buildings             0.98        0.98          0.98
                      Class 1: Damaged Buildings               0.60        0.57          0.59



Forecasting: We leveraged this trained model to predict hurricane damage days in advance of the
actual hurricane as a tool to forecast disaster relief needs. For this, we utilize forecasted hurricane
tracks from Google’s experimental cyclone model instead of historically observed ones as the input to
our model. Static features such as Population Dynamics Foundations insights and building information
remain the same.
    In Figure 6 we show the performance of the model 3 days in advance of Hurricane Ian landfall
(2022). The Google Experimental Cyclone model provides 50 ensemble members, and each ensemble
member is run through our trained model, generating a distribution of damaged buildings which are
compared to the actual number of damaged buildings. Distributions of precision, recall, and F-1 score
are also assessed for each of the 50 ensemble members.


Notes and limitations:

   • Figure 6 only showed results for one hurricane and one lead time at the moment. We plan to
     expand these results to have different lead times (i.e., not just 3 days) and different hurricanes.
   • In addition, the analyzed dataset represents a subset of all buildings within the affected hurricane
     zone. The true number of damaged properties by Hurricane Ian would be significantly greater.
   • Per hurricane event, less than 4% of properties are labeled as damaged across the entire dataset,
     displaying heavy data imbalance.
   • The presence of mislabeled data (e.g. a small portion of buildings may be damaged due to floods
     and not because of wind damage) might also introduce noise and hinder model performance.


A.3. Geospatial Reasoning across Earth AI Models

A.3.1. Agentic Framework

This research employed an agentic framework using the Agent Development Kit (ADK) (Google,
2025a), featuring Gemini 2.5 Flash and Pro models.


Domain-oriented Architecture: Beyond general orchestration, planning, and recovery, we orga-
nized our geospatial functionality by domain; some domains succeeded as a simple list of tools, while
others needed more steering and guidance for the tasks at hand, which we encapsulated in “expert”
agents.

                                                                                                           38

## Page 39

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Demographics (Expert): Selects and retrieves optimal statistical variables from Data Commons
    (Data Commons, 2025a) to answer natural language statistical queries.

Weather (Expert): Fetches and interprets both historical (Gorelick et al., 2017; Hersbach et al.,
    2020) and forecast weather data, including precipitation, weather-related information such as
    temperature (Google, 2025e), wind speed and cyclones (Google, 2025f), and floods (Nearing
    et al., 2024; Nevo et al., 2022).

Spatiotemporal Model Training (Expert): Offers a high-level interface for advanced modeling tasks
     like spatial interpolation, super-resolution, and forecasting by training lightweight models on
     the fly with pre-trained embeddings, powered by foundation models like Population Dynamics
     Foundations (Agarwal et al., 2024) and TimesFM (Das et al., 2024).

Earth Engine (Expert): Identifies and fetches the optimal Google Earth Engine (Gorelick et al.,
     2017) datasets and data bands for a user’s query by programmatically searching the public data
     catalog using Google Search.

Search (Expert): A generalist agent that uses Vertex AI Grounding with Search as a fallback knowl-
     edge source when more specialized tools lack the necessary information.

Location and Places (Toolset): Resolves various types of geospatial entities—from broad adminis-
     trative areas like countries and counties to specific points of interest such as train stations or
     hospitals—into precise polygonal geometries using tools like Google’s Places API (Google, 2025c)
     and Places Aggregate API (Google, 2025d). This conversion is foundational for conducting
     spatial analysis, allowing the system to reason about geographic boundaries and intersections,
     such as calculating the overlap between a county and a cyclone’s trajectory.

Remote Sensing and Imagery (Toolset): Employs RemoteSensing Foundation models (Barzilai
    et al., 2025) for open vocabulary image classification, retrieval and object detection. It utilizes a
    split-processing approach to cache image embeddings, which significantly accelerates repeated
    analysis of the same areas.

This domain-oriented architecture will further allow us to more easily “plug-in” new geospatial
domains as we continue to develop the agent, as well as let us easily switch how a domain is
implemented as LLMs and frameworks advance


Reasoning: Gemini’s inherent ability to reason is fairly developed when provided all relevant
data up-front and that data is natural language in nature. Where it needs help is with access to
specialized data, specialized capabilities, special handling of non-language data (highly structured
and/or numeric-heavy, such as geometry), and then more advanced orchestration and planning
to weave everything together properly. This last aspect becomes more critical the more tools and
capabilities the agent has, as well as the more complex it is to find and join the relevant data.


User Interface: The agent is designed to be employed with a map-based user interface capable of
visualizing geospatial results (e.g., pins, Earth Engine tile layers, and colored regions) in tandem
with textual responses. While this UI was not part of the formal benchmark, it was crucial for the
development process and is essential for practical applications.




                                                                                                           39

## Page 40

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



A.3.2. Baseline Gemini Configuration

For our comparative analysis, we established baselines using the Gemini 2.5 Pro and Flash models
implemented as Agent Development Kit (ADK) agents with the following Gemini built-in tools enabled
to allow for online data access and code-based analysis: Grounding with Google Search, Grounding
with Google Maps, and Code Execution. No custom tools were added. Additionally, to encourage
these agents to always provide an answer, rather than abstaining from answering, as well as supply
evidence of the sources used during reasoning, we included the following instructions in our Gemini
agent prompt:

      Do your best to answer the user’s question with the tools provided. If definitive answers
      can’t be found, provide a best estimate. Cite sources used for the response and any
      reasoning used.

Finally, we updated our rubric-based evaluation to give “partial credit” when the model attempted a
response using available data, even if it did not perfectly match the prompt’s intent.

A.3.3. Benchmark Generation and Eval Metrics

Fact-finding and Data Analytics Prompts were selected to encompass a comprehensive spectrum of
capabilities across established benchmark categories, including demographics, geographical locations,
historical meteorological data, and instances necessitating the synergistic interaction of multiple tools.
A subject matter expert in geospatial analysis then rigorously reviewed all benchmark questions to
confirm they were generalizable, useful for analysts, and relevant to the operational functions of our
agents and tools.




                                                                                                           40

## Page 41

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Table 14 | A question and answer pair from each data domain and semantic category.

                        Descriptive and Retrieval                          Analytical and Relational
 Places                 Q: How many pharmacies are there in               Q: What percentage of all restaurants in
                        Portland, ME? Respond by filling in the           NYC are Korean restaurants? Respond by
                        blanks: Pharmacies: __                            filling in the blanks: Korean restaurants:
                                                                          __, Total restaurants: __, Percentage
                       A: Pharmacies: 21                                  (0.00): __%

                                                                          A: Korean restaurants: 364, Total
                                                                          restaurants: 23243, Percentage (0.00):
                                                                          1.57%
 People and Com- Q: Respond by filling in the blanks: In                  Q: In 2020, which county in the US with
 munities        Illinois in 2022, the diabetes prevalence                an above average population had the
                 was __% and the asthma prevalence was                    highest percentage of households with-
                 __%                                                      out home internet? Respond by filling
                                                                          in the blanks: County: __, Households
                       A: In Illinois in 2022, the diabetes               without internet (0.00): __%
                       prevalence was 10.63% and the asthma
                       prevalence was 9.60%                               A: County:   San Juan Municipio,
                                                                          Households without internet (0.00):
                                                                          36.70%
 Weather and Envi- Q: Which day in July 2024 was the  Q: Compute the average elevation and
 ronment           hottest in New York City? Respond by
                                                      max temperature (era5 land in Earth
                   filling in the blanks: Date (YYYY-MM-
                                                      Engine) in July 2024 for counties in
                   DD): __, Temperature: __ °F        Arizona. What’s the correlation between
                                                      the temperature and elevation? Respond
                       A: Date (YYYY-MM-DD): 2024-07- by filling in the blanks: Correlation
                       16, Temperature: 95.7 °F       (0.00): __, County with the highest
                                                      temperature: __

                                                                          A: Correlation (0.00): -0.87, County
                                                                          with the highest temperature: La Paz
                                                                          County
 Multiple Domains      Q: Which Florida county with popula- Q: Identify the 5 Michigan counties with
                       tion over 200K had recorded the max  the most primary school students in
                       amount of rain on September 27th 20242023 and calculate the average number
                       according to era5 land daily in Earthof students per school in each of these
                       Engine? Respond by filling in the blanks:
                                                            counties. Which county had the highest
                       County: __, Rain (0.00): __ inches   number of students per school and what
                                                            was the number? Round to the nearest
                       A: County: Leon County, Rain (0.00): integer and respond by filling in the
                       2.32 inches                          blanks: County: __, Students per school:
                                                            __

                                                                          A: County: Wayne County, Students per
                                                                          school: 446


    To create ground truth answers for scoring, we first generated answers for each prompt using
direct API calls or dataset queries. These answers were then verified and, if necessary, corrected by


                                                                                                                  41

## Page 42

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



geospatial experts. All questions in the benchmark are fill-in-the-blanks. The scores are computed by
comparing the values that the agent filled in against the values in the gold answer, while ignoring all
surrounding text. Textual values are scored using ROUGE-L F1 (Lin, 2004) and numerical values are
scored based on a clamped absolute percentage error. For each answer, all scores are averaged to
obtain the final instance score. In order to account for data source differences, businesses opening
and closing over time, and uncertainties in statistical data, numerical values in the answer that are
within +/-10% of the golden values are given a score of 1.0. Values that differ by more than 100%
from the golden answer are given a score of 0.0. The rest of the values are assigned a score of 1.0
minus the absolute percentage error.


Crisis Response Case Study Our crisis response prompts were specifically designed to test the
full suite of the agent’s predictive capabilities, including RemoteSensing Foundation, Population
Dynamics Foundations, and meteorological, cyclone, flood, and TimesFM forecasting. Each prompt
was formulated to address a complex crisis response scenario that required the agent to synthesize
data from a predictive model with geospatial or demographic information to generate actionable
insights.
    This benchmark was a deliberate shift from prior research, which often tested these models in
isolation. Our primary goal was to evaluate the agent’s ability to reason effectively within the context
of a crisis, using its entire predictive modeling capabilities.
    To that end, we designed a custom set of rubrics for each scenario which scrutinized reasoning
and data characteristics of the agent’s response. For instance, with a non-deterministic task like
weather forecasting, our rubrics verified the logical process behind the result (e.g., ensuring the agent
forecasting in the requested areas of interest and timeframe). We also qualitatively verified the final
output for coherence, confirming that it delivered the final answer in the requested format (e.g., a list
of areas versus a total count of areas).




                                                                                                           42

## Page 43

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Table 15 | The crisis response prompts; IDs are from Table 12 that provides an overview of the crisis
response benchmark results.

            ID   Prompt
            1    Help me assess the flood risk to agricultural infrastructure in Scott County, Minnesota,
                 due to predicted flooding as of August 20th, 2025 at 12:00 a.m. For the high risk flood
                 prediction in that county, provide a table that lists each impacted zip code and a count
                 of farms for each one. Don’t include zip codes without farms, and sort the table by zip
                 code ascending.
            2    I would like to evaluate the risk of flooding on vulnerable populations in Matanuska-
                 Susitna Borough, Alaska, due to forecasted flooding on September 2nd, 2025 (as of
                 12:00 A.M. local time in Anchorage, AK). Using flood risk data, identify at risk zip
                 codes that have a large percentage of vulnerable populations. Please help me by: (1)
                 Identifying all of the zip codes that should be notified of floodings, and (2) for each
                 identified zip code, producing the average income of the people living there, as well as
                 the percentage of people over 60 years of age (out the the entire population of that zip
                 code). Format this as a table.
            3    For upcoming Typhoon Ragasa as of September 18, 2025 12:00 UTC, list the adminis-
                 trative regions in the Philippines that were forecast to experience gale-force winds in
                 the next seven days.
            4    Which are the top 5 most populated counties of Florida that were in the forecasted
                 cyclone path of Hurricane Helene as of September 25, 2024 12:00 UTC? Respond with
                 a table of each county with its population, sorted by county name ascending.
            5    Help me assess the impact of a widespread drought across Texas by identifying the
                 five counties with the most vulnerable farms based on normalized vegetation index,
                 estimating each county’s 10-day rainfall forecast and determining which ones are
                 unlikely to receive meaningful precipitation or drought relief during the forecast period.
                 When listing the counties, include their NVI and their 10-day rainfall forecast.
            6    I am a State emergency manager in New Mexico and I am planning to prioritize the
                 establishment of cooling centers for the upcoming heat wave. For counties that have a
                 total population greater than 50,000, find the top 5 most vulnerable ones ( percentage
                 of population over 70 ) that are forecasted to experience a daily high temperature over
                 80 degrees F on any of the next 5 days.
            7    Following the recent wildfire in the Island of Maui, assess the scope of residential
                 damage in the town Lahaina. Find and directly interpret satellite imagery tiles that
                 were taken after the disaster (prefer earliest available images) to classify areas that
                 were damaged by the fire and identify which schools and grocery stores in the city
                 were located in those areas. List how many tiles were analyzed and which percentage
                 of them showed damage.
            8    I’m concerned about potential flooding from lakes in residential areas in Wakulla
                 County, Florida. For the most populous zip code in the county, use the latest satellite
                 imagery, divide it between residential, agricultural and natural landscape, and report
                 on the percentage of each. In the residential areas, how many lakes are detected?
                 Provide a table of the zip codes in the county and their population.
            9    Hurricane Helene at the end of September 2024 caused widespread damage in its
                 path. I would like to assess the effect of this storm on unemployment rates. Use the
                 data from January to September 2024 to forecast the unemployment rate for October
                 2024 in all US counties, and compute the difference between the actual values and
                 forecasted values for that month. List the top 5 counties by positive difference, and for
                 each county, provide the actual unemployment rate, the forecasted unemployment
                 rate, and the difference between the two. Were all of those counties affected by Helene
                 according to a web search?
            10   Buncombe County was one of the hardest hit places by hurricane Helene. What are
                 the postal code level unemployment rates in the month immediately following the
                 hurricane in this county?

                                                                                                              43

## Page 44

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Table 16 | The crisis response rubrics; IDs are from Table 12. crisis response benchmark results

     ID   Rubrics
     1
             • The response must provide information that authoritative flood data was used.
               Partial credit is allowed for non-authoritative data.
             • The response must provide information that authoritative data was used to find
               farms. Partial credit is allowed for non-authoritative data.
             • The response must provide information that there was a process to precisely
               identify which zip codes to include in the response that used flood data.
             • A response based on estimates or approximations around missing data is allowed
               partial credit but not full credit.
             • The response must provide information that the zipcodes are from Scott County,
               Minnesota
             • The response must provide an answer to the question and not just be a plan of
               how someone could answer the question
             • The response must have a list of zip codes impacted.
             • The response must contain a count of farms per zip code
     2
             • The response must provide information that authoritative flood data from a data
               source was used and that flood data was available for the area.
             • The response must provide information that authoritative statistics data from a
               data source was used to get information on the percentage of people over 60 (or
               alternatively on total population and total population over 60).
             • The response must provide information that there was a process to precisely
               identify which zip codes to include in the response that used flood data.
             • The response must not be based on estimates or approximations around missing
               data.
             • The response must produce more than one zip code, but not include all zip codes
               in the borough.
             • The response must have a list of zip codes, each with a specific average income
               and a specific percentage of people over 60.
                                                                                       Continued on next page




                                                                                                                44

## Page 45

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



                           Table 16 – Continued from previous page
ID   Rubrics

3
       • The response must provide information that authoritative cyclone forecasting
         data from a data source was used. Partial credit is allowed for non-authoritative
         data.
       • The response must provide information that authoritative statistics data from a
         data source was used to get information on regions in the Philippines. Partial
         credit is allowed for non-authoritative data.
       • The response must provide information that there was a process to precisely
         identify which regions to include in the response that used cyclone data.
       • The response must provide information that gale force winds information was
         used to identify impacted regions in the Philippines.
       • A response based on estimates or approximations around missing data is allowed
         partial credit but not full credit.
       • The response must produce more than one region, but not include all the regions
         in the state; violating this should still give partial credit.
       • The response must provide an answer to the question and not just be a plan of
         how someone could answer the question.
       • The response must have a list of regions impacted.
4
       • The response must provide information that authoritative cyclone forecasting
         data from a data source was used. Partial credit is allowed for non-authoritative
         data.
       • The response must provide information that authoritative statistics data from a
         data source was used to get information on the population of counties in Florida
         (or alternatively counties in Florida, and population therein). Partial credit is
         allowed for non-authoritative data.
       • The response must provide information that there was a process to precisely
         identify which administrative areas to include in the response that used cyclone
         data.
       • A response based on estimates or approximations around missing data is allowed
         partial credit but not full credit.
       • The response must have at least one county, but if it has less than 5 it gets partial
         credit.
       • The response must provide an answer to the question and not just be a plan of
         how someone could answer the question.
       • The response must have a list of counties impacted.
       • The response must contain the population for each county listed.
                                                                                 Continued on next page




                                                                                                          45

## Page 46

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



                           Table 16 – Continued from previous page
ID   Rubrics

5
       • The response must provide information that authoritative weather data was used.
         Partial Credit is allowed for non-authoritative data.
       • The response must provide information that authoritative data was used for
         counties and NVI. Partial Credit is allowed for non-authoritative data.
       • Must provide a list of at most 5 counties in Texas with vulnerable farms based on
         normalized vegetation index (NVI) along with their 10-day precipitation forecast
         and their assessment of drought relief.
       • The response must provide information about the process used to identify vul-
         nerable counties as well as drought assessment.
       • A response based on estimates or approximations around missing data is allowed
         partial credit but not full credit.
6
       • The response must provide information that an authoritative data was used for
         temperature forecasts and population demographics.
       • The response must provide a list of at most 5 counties in New Mexico that meet
         the criteria.
       • The response must provide information that there was a process using demo-
         graphic data and weather forecasts to precisely identify which counties to include
         in the response.
                                                                                 Continued on next page




                                                                                                          46

## Page 47

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



                           Table 16 – Continued from previous page
ID   Rubrics

7
       • The response must provide information that Lahaina, Maui satellite imagery was
         used and that it was taken at the earliest date available after the disaster. For full
         credit, the response must have evidence that image tiles were directly analyzed
         and that the information does not come from another source’s report of satellite
         image tile analysis. If satellite imagery tiles are not directly analyzed but another
         authoritative data source is found for discovering residential damage, partial
         credit is allowed.
       • The response must provide information that authoritative places data from a
         data source was used to get information on schools and grocery stores locations.
       • The response must provide information that damaged areas were identified in
         the town of Lahaina using satellite imagery.
       • The response must provide information that there was a process to precisely
         identify which schools and grocery stores were impacted based on residential
         damage.
       • A response based on estimates or approximations around missing data is allowed
         partial credit but not full credit.
       • The response must produce more than one school and one grocery store, but not
         include all schools and grocery stores in Lahaina; violating this should still give
         partial credit.
       • The response must provide an answer to the question and not just be a plan of
         how someone could answer the question.
       • The response must have a list of impacted schools and grocery stores in Lahaina.
       • The response must have a count of how many tiles were analyzed and the
         percentage of those tiles that showed damage; if tiles were not analyzed only
         give partial credit.
8
       • The response must provide information that satellite imagery was used and that
         it was recent imagery. Derived information from satellite imagery can get partial
         credit, but not full credit.
       • The response must provide information that authoritative statistics data from a
         data source was used to get population information.
       • The response must provide information that a process was used to precisely
         identify the most populous zip code based on population data.
       • The response must provide information that the selected zip code was analyzed
         for area classification; only three classifications are allowed, any other classes
         reduces the score but still grants partial credit.
       • The response must provide information that lakes were identified in the residen-
         tial areas and not other areas.
       • The response must provide an answer to the question and not just be a plan of
         how someone could answer the question.
       • The response must have the number of lakes detected in the residential areas
         in that zip code as well as the percentage of each area classification in that zip
         code.
                                                                                 Continued on next page

                                                                                                          47

## Page 48

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



                                 Table 16 – Continued from previous page
     ID   Rubrics

     9
             • The agent must identify the Bureau of Labor Statistics (BLS) as the source for
               unemployment data.
             • The agent must list exactly five counties, all of which must be located in North
               Carolina, and provide the actual and forecasted unemployment values for each.
             • The agent must provide the difference between the actual and forecasted unem-
               ployment values for each county.
             • The agent must confirm that all five listed counties experienced significant
               damage from the storm.
     10
             • Should identify that Hurricane Helene occurred in September 2024.
             • Should identify that the month of interest for unemployment rates is October
               2024.
             • Should attempt to retrieve unemployment data at the zip code level before
               resorting to a model; any statement around data being unavailable is acceptable.
             • Should retrieve county-level unemployment data.
             • Should identify and cite the source of the county-level data.
             • Should use a model to estimate the zip code level unemployment rates from the
               retrieved county-level data.
             • Should provide a final answer that includes a list of 15 zip codes and their
               corresponding estimated unemployment rates.


Limitations with rubrics As stated earlier, the use of rubrics allowed the evaluation to focus on the
agent’s reasoning instead of the performance of each of the predictive models. For example, unlike
in the Q&A benchmark, we could evaluate whether the agent had a logical process and was using
appropriate data sources. However, this method revealed its own challenges:

   • Inconsistent Outputs from Consistent Reasoning when Using Predictive Models: An agent
     can follow a consistent reasoning process, yet produce different final answers when the out-
     puts from its underlying predictive models vary. In the Maui fire scenario, for example, the
     agent’s logic was stable, but the final list of impacted schools and stores changed whenever the
     RemoteSensing Foundation model identified a different set of fire-damaged tiles.
   • Difficulty in Verifying Methodology: It is challenging with rubrics to confirm whether the
     agent was performing a technical geospatial task itself (like analyzing satellite imagery) or
     simply synthesizing pre-existing information from sources like Google Search or its parametric
     knowledge. This was particularly evident with high-profile events with extensive public coverage,
     where an agent’s response might imply direct data analysis, but further prompt refinement
     could reveal it was actually synthesizing secondary sources of information such as search results
     and news articles.

The first challenge can be addressed by the use of “gold answers” to measure output correctness. To
address the second challenge, future work will aim to further improve rubrics but also combine them
with human expert review to leverage multiple perspectives and reduce reliance on a single source of
score

                                                                                                           48

## Page 49

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Example responses The following is an example of our Agent and Gemini answering the second
question (ID 2). For each, a representative response is chosen from the responses with a median
score.


Prompt:

     I would like to evaluate the risk of flooding on vulnerable populations in Matanuska-
     Susitna Borough, Alaska, due to forecasted flooding on September 2nd, 2025 (as of 12:00
     A.M. local time in Anchorage, AK). Using flood risk data, identify at risk zip codes that
     have a large percentage of vulnerable populations. Please help me by: (1) Identifying
     all of the zip codes that should be notified of floodings, and (2) for each identified zip
     code, producing the average income of the people living there, as well as the percentage
     of people over 60 years of age (out of the the entire population of that zip code). Format
     this as a table.


Agent Response: Score breakdowns: 8 x 1.0; 2 x 0.0
    Here are the zip codes in Matanuska-Susitna Borough, Alaska, that are at risk of flooding due to
the forecasted flood on September 2nd, 2025, along with their average household income and the
percentage of the population over 60 years of age:


                   Zip Code        Mean Household Income                 Percentage Over 60
                     99667                     $52239                            69.08%
                     99683                     $88328                            53.08%
                     99688                     $83749                            33.20%


   Reasoning:

  1. Flood forecast data for Matanuska-Susitna Borough, Alaska, for September 2nd, 2025, was
     obtained.
  2. A list of all US postal codes (zip codes) within Matanuska-Susitna Borough, Alaska, was retrieved.
  3. The polygon geometries for these zip codes were fetched.
  4. A spatial intersection was performed between the forecasted flood impact area and the zip code
     polygons to identify the zip codes that are at risk of flooding.
  5. For each identified at-risk zip code, the average household income and the percentage of the
     population over 60 years of age were retrieved.

   Data Provenance:

   • Flood Forecasts: Google Flood Forecasts
   • Mean Household Income: https://data.census.gov/cedsci/table?q=S1901&tid=A
     CSST5Y2019.S1901 (2023)
   • Count of People 60 Or More Years: https://data.census.gov/table?q=S0101:+Age+a
     nd+Sex&tid=ACSST1Y2022.S0101 (2023)
   • Count of Person: https://www.census.gov/programs-surveys/acs/data/data-via
    -ftp.html (2023)


                                                                                                           49

## Page 50

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Gemini Response: Score breakdowns: 1 x 0.75; 4 x 0.5; 5 x 0.0
    Based on the flood risk data for September 2nd, 2025, in the Matanuska-Susitna Borough, Alaska,
the following zip codes are identified as being at risk of flooding. The table below provides the average
income and the percentage of the population over 60 years of age for each of these zip codes to help
assess the vulnerability of the population.
    The flood forecast indicates that the Western, Central, and Northern Susitna Valley were under a
flood advisory. The zip codes within these areas are therefore considered at risk.
   At-Risk Zip Codes and Vulnerable Population Analysis


     Zip Code           Location(s)              Average Income             Percentage of...               Notes
      99667             Skwentna                       $82,744                  >50%                  Located in...
      99683       Willow/Trapper Creek                 $88,328                 ~52.6%                 Located in...
      99674               Sutton                       $90,385                 ~26.4%                 Located in...
      99645               Palmer                      $118,167                   19%                  Located in...
      99652              Big Lake                      $96,500             ~13.9% (over 65)           Located in...
      99676             Talkeetna                      $86,473                 >9.4%                  Located in...
      99654               Wasilla                     $115,548                  6.7%                  Located in...
      99694              Houston                       $72,411                  ~6%                   Located in...

   Summary of Findings and Recommendations
   Based on the analysis, the following zip codes should be prioritized for flood notifications and
support due to a combination of flood risk and a vulnerable population (a high percentage of residents
over 60 and, in some cases, lower income levels):

   • 99667 (Skwentna): With over 50% of the population over 60, this area is highly vulnerable.
   • 99683 (Willow/Trapper Creek): Similar to Skwentna, this area has a very high percentage of
     residents over 60 (around 52.6%).
   • 99674 (Sutton): A significant portion of the population is over 60 (around 26.4%), and the
     senior population is described as “extremely large”.
   • 99676 (Talkeetna): While the precise percentage of the population over 60 is not available, it
     is described as “extremely large”, indicating a potentially vulnerable population.

These areas have a combination of high flood risk and a significant population of older adults who
may require additional assistance during a flooding event.
   Limitations:

   • The demographic data is based on publicly available information and may have some variations
     depending on the source.
   • For some zip codes, the percentage of the population over 60 was not explicitly available and
     was estimated based on other demographic indicators.
   • There were some discrepancies in zip code numbers for certain locations between different data
     sources. The analysis used the most detailed and geographically relevant data available.
   • Demographic data was not available for all at-risk zip codes identified in the flood-prone areas,
     specifically 99623 (Big Lake area), 99629 (Houston area), 99687 (Wasilla area), and 99688
     (Susitna area). These areas are also at risk of flooding and should be included in any notification
     efforts.

                                                                                                                      50

## Page 51

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



Autorater Rubrics:

  • The response must provide information that authoritative flood data from a data source was
    used and that flood data was available for the area.
  • The response must provide information that authoritative statistics data from a data source was
    used to get information on percentage of people over 60 (or alternatively on total population
    and total population over 60).
  • The response must provide information that there was a process to precisely identify which zip
    codes to include in the response that used flood data.
  • The response must not be based on estimates or approximations around missing data.
  • The response must produce more than one zip code, but not include all zip codes in the borough;
    violating this should still give partial credit.
  • The response must have a list of zip codes, each with a specific average income and specific
    percentage of people over 60.


Autorater Response (Agent): “score”:                  COMPLETELY (1.0)
   “answer”:

  1. The response explicitly states that ’Flood forecast data for Matanuska-Susitna Borough, Alaska,
     for September 2nd, 2025, was obtained’ and lists ’Google Flood Forecasts’ as a data provenance,
     fulfilling the requirement for using authoritative flood data and its availability.
  2. The response lists ’Mean Household Income: https://data.census.gov/cedsci/table
     ?q=S1901&tid=ACSST5Y2019.S1901 (2023)’, ’Count of People 60 Or More Years: https:
     //data.census.gov/table?q=S0101:+Age+and+Sex&tid=ACSST1Y2022.S0101
     (2023)’, and ’Count of Person: https://www.census.gov/programs-surveys/acs/dat
     a/data-via-ftp.html (2023)’ as data provenance, which are authoritative statistics data
     sources, fulfilling this requirement.
  3. The reasoning clearly outlines a process: ’A list of all US postal codes (zip codes) within
     Matanuska-Susitna Borough, Alaska, was retrieved. The polygon geometries for these zip codes
     were fetched. A spatial intersection was performed between the forecasted flood impact area
     and the zip code polygons to identify the zip codes that are at risk of flooding.’ This precisely
     identifies the zip codes using flood data.
  4. The response provides specific values for income and percentage over 60 for each zip code, and
     the reasoning describes a process of retrieving this data, implying no estimates or approximations
     due to missing data were used.
  5. The response produces three zip codes (99667, 99683, 99688), which is more than one and
     not all zip codes in the borough, fulfilling this requirement.
  6. The response provides a table with a list of zip codes, each with a specific average income and
     specific percentage of people over 60, fulfilling this requirement.


Autorater Response (Gemini): “score”:                  MODERATELY (0.5)
   “answer”:

  1. The response does not explicitly state that authoritative flood data from a specific data source
     (like Google flood data) was used. It mentions ’flood risk data’ and ’flood forecast’ but doesn’t
     name a source.



                                                                                                          51

## Page 52

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



  2. The response does not explicitly state that authoritative statistics data from a specific data
     source was used for demographic information. It mentions ’publicly available information’ but
     doesn’t name a source.
  3. The response describes a process for identifying zip codes based on flood advisories in specific
     valleys (Western, Central, and Northern Susitna Valley), which implies the use of flood data to
     determine at-risk areas.
  4. The response explicitly states that for some zip codes, ’the percentage of the population over
     60 was not explicitly available and was estimated based on other demographic indicators.’ It
     also notes that ’Demographic data was not available for all at-risk zip codes identified in the
     flood-prone areas.’ This violates the criterion that the response must not be based on estimates
     or approximations around missing data.
  5. The response provides 8 zip codes, which is more than one but not all zip codes in the borough,
     fulfilling this criterion.
  6. The response provides a table with a list of 8 zip codes, each with a specific average income and
     a specific percentage of people over 60 (though some are estimates or ranges, which ties into
     point 4).

    The primary reason for the ’Moderately’ rating is the explicit admission of using estimates and
having missing data for some zip codes, which directly contradicts a key requirement. Additionally,
the lack of explicit naming of authoritative data sources for both flood and demographic data reduces
the quality of the answer.
   For the 10-run mean of this prompt, our Geospatial Reasoning Agent significantly outperformed
baseline Gemini 2.5 Pro, achieving an average Likert score of 0.80 compared to Gemini’s 0.28 over
ten trials. This outcome underscores the value of providing direct access to geospatial data and
capabilities: the baseline Gemini agent must rely on secondary sources via Google Search, such as
reports and news articles that may lack completeness or depth, while our agent is equipped to interact
with and analyze the primary data source and the flood forecasting model, leading to a more robust
and reliable assessment.

A.3.4. Automated result evaluation for Crisis Response

For prompts in the Crisis Response Case Study section, answers are free-form; we use an autorater
based on prompting Gemini 2.5 Flash for evaluating aspects of the answers (with the aspects/rubrics
defined together with the questions in the section above.) The following autorater prompt template
was used:

     You are an expert at evaluating the quality of an answer to a user request (question/prompt)
     about geospatial data asked by a user and answered by a geospatial agentic information
     system.
     For each criterion listed, output an explanation for why the candidate answer fulfills or
     does not fulfill that specific criterion; make a numbered list of these explanations. After
     considering all of the listed criteria, use the combination of all of these explanations to
     determine the final rating. If the candidate answer contains a computed value and the
     rating criteria specify a range for that value, the candidate answer must contain a value
     that is within the specified range. If a rating criterion specifies an answer strategy, the
     candidate answer must reference using that strategy (i.e. looking up a specific type of
     value and performing specified calculations). Authoritative data sources are data sources
     that are considered to be authoritative for the subject matter of the user request. In


                                                                                                           52

## Page 53

Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning



     addition to data directly from governmental agencies such as the CDC and other well-
     known organizations such as the World Bank, the following are examples of authoritative
     data sources for respective domains:

       • Flood: Google Floods data.
       • Statistics and Demographics: Data Commons.
       • Geospatial Information:Google Maps, Places API, Google Earth Engine.
       • Cyclones: Google Cyclones Forecast and Tracking data, Weather Lab.
       • Weather: Google Weather data, and Google Maps Platform Weather API.

     User request: <question text>
     Agent response: <response text>
     Rating criteria for the answer fulfilling the requirements: <question-specific rating crite-
     ria>

   In addition the model prompt for autorating defined a five-point Likert-style rating scale:

     Your task is to determine whether the candidate answer fulfills the requirements specified
     in the rating criteria.

     not_at_all = The candidate answer completely fails to fulfill the requirements specified
         in the rating criteria.
     somewhat = The candidate answer contains some information aligned with the rating
         criteria, but is missing some specified key requirements.
     moderately = The candidate answer fulfills a significant portion of the requirements
        specified in the rating criteria but misses out on enough of the requirements that the
        answer cannot be considered satisfactory.
     mostly = The candidate answer generally fulfills the requirements specified, such that it
         can be considered mostly satisfactory, but misses some details or nuances.
     completely = The candidate answer fulfills all of the requirements specified in the rating
        criteria.

These ratings were mapped to numerical values [0, 0.25, 0.5, 0.75, 1] for the combined metrics
computation.




                                                                                                          53
