# GIPHY Improves GIF Quote Search with Cloud Vision

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-26

GIPHY intern Bethany Davis indexed Google Cloud Vision OCR results for GIF captions in Elasticsearch, using Luigi batch processing, AWS SQS for data transfer, and a match phrase query to preserve quote word order. Processing time fell from more than 80 hours to eight; an A/B experiment reported a 0.5% overall click-through-rate increase, with gains of 32% and 31% for two longer quote queries.

## Practical use

It gives a concrete pipeline for adding image-text metadata to search and demonstrates batch optimization, relevance weighting, and A/B validation for quote and long-phrase retrieval.

## Evidence and limitations

The results come from one product's internal tools and experiment. The overall gain was modest and varied substantially by query; sample sizes, statistical significance, and generalizability to other search settings were not reported.

[Source](https://blog.google/innovation-and-ai/products/giphy-engineering-intern-goes-gif-stance-google-cloud-vision)
