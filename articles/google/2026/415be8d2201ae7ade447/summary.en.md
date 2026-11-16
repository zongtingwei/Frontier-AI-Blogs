---
article_id: 415be8d2201ae7ade447
source_content_hash: 9b274128ea923e0c815678fe1fd33b5385638e7910efe4a06906937f7d376678
source_summary_hash: a202905f4ba104d2a9c787695b9401d8fe16c8074ac2c132a7f153950724cd58
generated_at: '2026-11-16T15:49:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Earth AI, an interoperable family of geospatial AI models orchestrated
  by a customizable
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: a76f668f486ab8fc19e70db3ef4255bfdc8430e2f946428a32f3c7231af95582
---

# Earth AI: Unlocking Geospatial Insights with Foundation Models and Cross-Modal Reasoning

The report introduces Earth AI: a family of geospatial foundation models covering imagery (Remote Sensing Foundations), population (Population Dynamics Foundations), and environment (weather, flood, cyclone models), plus a Gemini-driven Geospatial Reasoning Agent built with ADK. For imagery, RS-SigLIP2 achieves state-of-the-art zero-shot classification and cross-modal retrieval on multiple public benchmarks; RS-OWL-ViT-v2 reaches zero-shot mAP of 31.83%/29.39% on DOTA/DIOR, rising to 53.96%/53.21% with 30 labeled FLAME few-shot samples; RS-Global MTP scores 81.70% on FMoW classification, 65.72% on FLAIR segmentation, and 85.50% on DIOR detection. For population, embeddings extend to 17 countries with a new monthly time-series version; four-variable spatial interpolation averages R² of 0.85, cross-country extrapolation (predicting France) beats IDW/RBF baselines, and dynamic embeddings consistently outperform the July 2023 static embeddings on COVID-19, flu, and RSV emergency-visit extrapolation tasks. Combining models yields gains: AlphaEarth+Population Dynamics predicts 20 FEMA risk indices with mean R² 0.60 (0.54 each alone) and 21 CDC health indicators with mean R² 0.60. On a 100-question QA benchmark the Agent scores 0.82±0.02 versus 0.50 for Gemini 2.5 Pro without custom tools; on 10 crisis-response prompts (rubric-scored) it averages Likert 0.87 versus 0.38.

## Practical use

Useful for understanding training methods for multimodal geospatial foundation models (Gemini synthetic captions, MAE + multi-task pretraining, graph neural network population embeddings), the empirical benefits of model combination, and the architecture and evaluation of a geospatial agent; the report also provides concrete experimental setups and numerical results for FEMA, CDC, cholera prediction, and hurricane damage prediction.

## Evidence and limitations

Main results come from retrospective evaluation on Google-built benchmarks and public datasets; Hurricane Ian damage prediction is a single-event, single-lead-time analysis with severe class imbalance and label noise; external validation of population embeddings mostly relies on third-party collaborations, some still in progress. The crisis-response evaluation uses only 10 prompts with rubrics and automated graders, and the report acknowledges insufficient testing of out-of-distribution queries and tool-orchestration failures; imagery models are currently limited to high-resolution RGB without temporal downstream tasks; the report is an arXiv preprint, not peer-reviewed.

[Source](https://arxiv.org/pdf/2510.18318)
