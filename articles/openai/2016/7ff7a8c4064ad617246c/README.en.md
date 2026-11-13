# Semi-supervised knowledge transfer for deep learning from private training data

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-10-18

The article introduces PATE (Private Aggregation of Teacher Ensembles): multiple teacher models are trained on disjoint sensitive data, and noisy voting among teachers guides a student model, with the teachers never published. The student cannot access individual teachers or the underlying data, and its privacy can be formalized with differential privacy even against attackers who inspect the student's internals. The authors report that, combined with improved privacy analysis and semi-supervised learning, the method achieved leading privacy-utility trade-offs on MNIST and SVHN at the time.

## Practical use

Offers a research approach for sensitive-data settings that transfers knowledge from teacher ensembles to a publishable model, and shows the privacy guarantee holds even when the model's internals are visible.

## Evidence and limitations

Only the abstract is provided; no specific privacy budgets, noise settings, or experimental numbers. Results are limited to the stated image datasets, and medical records serve only as motivation, not clinical validation.

[Source](https://openai.com/index/semi-supervised-knowledge-transfer-for-deep-learning-from-private-training-data)
