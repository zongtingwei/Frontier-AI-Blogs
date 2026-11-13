---
article_id: f4acedf932af53423013
source_content_hash: 076d994eaee4ab29bd54936dcef12c439a7382c38bc1dba0e0b64462faacdcc2
source_summary_hash: 0442d9d95235dd30b87b9ec7e01179b54a607528bb84e8f72360c8c0d7f2d66e
generated_at: '2026-11-13T15:28:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT is evaluated on classification and attribute rating performance
  against 1000+ human annotated tasks across a range of topics and data.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: bf2ca0539505f66394cd84654ec6e4f98b0566df4ac975dc0ebe3ef68cd4a452
---

# GPT as a Measurement Tool: GABRIEL Software Package Technical Report

The report introduces GABRIEL, the Generalized Attribute-Based Ratings Information Extraction Library, a Python package released by OpenAI and Harvard researchers that wraps prompts around the GPT API to rate attributes, classify, rank, and extract facts from qualitative text, image, and audio data without training models; validation against more than 1,000 binary classification tasks and approximately 300 human-annotated Hugging Face datasets gives gpt-5 a weighted mean accuracy of 0.812 and a median of 0.85, with model–human-consensus correlations at least as high as individual-annotator–consensus correlations on most tasks and correlations of approximately 0.55–0.8 on tasks such as V-Dem and politeness. Tests comparing models with different training cutoffs, predicting Metacritic reviews, and using post-cutoff data such as county-level credit scores found no evidence of data-contamination bias, while synthetic-speech and signal-stripping experiments show shortcut-reasoning attenuation of 98% on synthetic data and 81% on real county-level regulatory reports, alongside a proposed debiased estimation method. Applications include congressional speeches from 1880–2022, Reddit toxicity, and county-level history curricula, culminating in a dataset of approximately 37,000 technologies that suggests the lag from invention to widespread adoption during the industrial era fell from about 50 years to about five, military technologies were adopted fastest, 27% faster than contemporaneous technologies, and measured attributes explain about 23% of variation in excess adoption lag.

## Practical use

The report offers social scientists an extensively validated LLM annotation method and an open-source workflow using gabriel.rate/classify/rank/extract to convert qualitative material into numerical data for political-text, public-opinion, and historical analyses. Appendices provide prompt templates, cost estimates placing the cheapest model at approximately 17,500 times less expensive than human crowdsourcing, and practical guidance such as separating training and test sets to prevent p-hacking.

## Evidence and limitations

Findings are limited to the tested GPT models and prompting framework, annotation accuracy is measured against human labels that are not themselves ground truth, and the descriptive and correlational validation does not support causal inference about technology adoption or other outcomes. The technology dataset draws on English Wikipedia and models' internal knowledge, with only small-scale human spot checks of extracted fields such as years and potential Wikipedia coverage bias; cost and efficiency estimates reflect the time of the report.

[Source](https://cdn.openai.com/pdf/7517a586-5bfa-4b87-bd3d-6ea0e9e844c7/GPT-as-a-measurement-tool.pdf)
