---
article_id: 230a64713b7a49213c2b
source_content_hash: 7ea17ca452a09ca062e4be9eef7295cb26610d63b1b0e4cb0f400220d48ace41
source_summary_hash: eb5d57e6d64798eed6f9dff5ad954d742db690d41a696f75644fa3b7fd292105
generated_at: '2026-11-16T11:12:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: My first iteration took 80+ hours but eventually I got it to run in
  just eight
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:45+00:00'
  input_hash: 316ca2c40f57b659828c633791e6a40ef093fd9a27b90d7f823a58c237e26ca5
---

# GIPHY Improves GIF Quote Search with Cloud Vision

GIPHY intern Bethany Davis indexed Google Cloud Vision OCR results for GIF captions in Elasticsearch, using Luigi batch processing, AWS SQS for data transfer, and a match phrase query to preserve quote word order. Processing time fell from more than 80 hours to eight; an A/B experiment reported a 0.5% overall click-through-rate increase, with gains of 32% and 31% for two longer quote queries.

## Practical use

It gives a concrete pipeline for adding image-text metadata to search and demonstrates batch optimization, relevance weighting, and A/B validation for quote and long-phrase retrieval.

## Evidence and limitations

The results come from one product's internal tools and experiment. The overall gain was modest and varied substantially by query; sample sizes, statistical significance, and generalizability to other search settings were not reported.

[Source](https://blog.google/innovation-and-ai/products/giphy-engineering-intern-goes-gif-stance-google-cloud-vision)
