# How AI training scales

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-12-14

The article reports that the gradient noise scale approximately predicts the largest useful batch size in neural network training, validated with experiments varying batch sizes on image recognition, language modeling, Atari, and Dota tasks. The metric helps locate the turning point where gains trade off between training time and total compute; experiments also observed that the noise scale generally increases as training progresses and harder tasks can accommodate larger batches, from which the authors infer that future training may be further parallelized.

## Practical use

Provides guidance for choosing batch sizes, planning data-parallel compute, and reducing costly hyperparameter tuning, helping judge whether adding parallel resources will still meaningfully shorten training time.

## Evidence and limitations

The prediction is an approximate relationship, and experiments tuned learning rates separately for different batch sizes. Evidence that stronger models parallelize more easily is still preliminary, and future growth in compute and capability is an inference, not a guarantee.

[Source](https://openai.com/index/how-ai-training-scales)
