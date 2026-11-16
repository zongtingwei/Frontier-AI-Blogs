---
article_id: c9753f8510c021d17168
source_content_hash: 745975d0e14c5bc29e986dfc56d54b7b34f025b51b473334edf768d409dc04ec
source_summary_hash: f98370f0e804b4693eedb3a52db958a7f61f6e2291a20ee8fec1d4e9b666823f
generated_at: '2026-11-16T15:51:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We trained a DLS using CXRs from 9 countries spanning Africa, Asia,
  and Europe
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: faa46ddafd00f8b5a47d558a466f956b3fdaa45446ffcd3926f13df00e04038f
---

# Deep learning for detecting pulmonary tuberculosis via chest radiography: an international study across 10 countries

Google Health developed a deep learning system (DLS) to detect active pulmonary tuberculosis from chest X-rays. It combines three modules: a Mask R-CNN lung-cropping model, an SSD detection model identifying TB-related imaging features such as nodules, cavities, and pleural effusion, and an EfficientNet-B7 classifier with attention pooling, trained with noisy student semi-supervised learning on over 150,000 unlabeled South African X-rays. Training used 160,187 images from 9 countries in Europe, India, and South Africa plus large-scale pretraining on 550,297 images. On a merged test set of 1,262 images from China, India, the US, and Zambia (217 culture- or GeneXpert-confirmed TB-positive cases), the DLS achieved an AUC of 0.90 (95% CI 0.87–0.92). At a pre-specified operating point of 0.45, sensitivity of 88% exceeded that of 9 Indian radiologists (median 74%, p<0.001), while specificity of 79% was non-inferior to the Indian radiologists (median 86%, p=0.003) and to 5 US radiologists; 15 of 16 matched comparisons were non-inferior. Specificity was 77% at 90% sensitivity and sensitivity 93% at 70% specificity, meeting WHO targets. AUC dropped to 0.81 in the HIV-positive subgroup (0.92 in HIV-negative). Results trended consistently on an independent South African mining test set. Simulation suggested that using the DLS as a triage tool before NAAT (GeneXpert) could reduce cost per detected positive case by roughly 40–80% at 1–10% prevalence (73–82% based on the India dataset performance).

## Practical use

Useful for understanding the architecture of a multi-country validated TB screening CAD system (cropping + detection + attention-pooled classification, noisy student), the multi-reader multi-case statistical comparison methods against radiologists (Obuchowski-Rockette-Hillis non-inferiority testing), region-specific operating point calibration, and a simulation framework for AI triage reducing GeneXpert confirmation costs.

## Evidence and limitations

The study is retrospective and the authors note prospective validation is needed; test-set prevalence was relatively high and low-prevalence performance was not evaluated; several datasets lacked HIV status and symptom variables, making subgroup analyses incomplete; the cost analysis is a simulation assuming DLS performance is unaffected by prevalence changes; the sputum smear subgroup included only 12 smear-positive and 14 smear-negative cases; the DLS had no access to clinical information while radiologists did; and the Zambia dataset, enriched via prior CAD4TB screening for imaging-abnormal TB-negative cases, failed the specificity non-inferiority test (p=0.504).

[Source](https://arxiv.org/pdf/2105.07540)
