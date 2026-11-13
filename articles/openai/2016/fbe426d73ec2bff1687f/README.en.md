# Adversarial Training Methods for Semi-Supervised Text Classification

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-05-25

Because sparse high-dimensional inputs like one-hot word representations do not suit small direct perturbations, the paper extends adversarial training and virtual adversarial training to text by perturbing word embeddings in a recurrent neural network. The authors report state-of-the-art results at the time on multiple semi-supervised and purely supervised benchmarks, with visualizations and analysis showing improved word embedding quality and greater resistance to overfitting during training; code links are provided.

## Practical use

Offers a concrete path for transferring regularization methods designed for continuous inputs to discrete text, serving as a reference for using unlabeled data and controlling overfitting in text classification.

## Evidence and limitations

The summary lists no datasets, metrics, improvement magnitudes, or experimental configurations; the state-of-the-art claim is limited to the paper's benchmarks and does not directly generalize to all text tasks.

[Source](https://openai.com/index/adversarial-training-methods-for-semi-supervised-text-classification)
