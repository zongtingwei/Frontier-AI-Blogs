# Deep Double Descent

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-05

The article reports double descent in CNNs, ResNets, and Transformers: as model size or training duration increases, test error may first fall, then rise, then fall again, with the peak typically in the critical regime where models can barely fit the training set. Adding data shifts this threshold, so the paper's translation experiments show cases where using 4.5x more samples worsened test performance for some medium-sized models; the authors note appropriate regularization often avoids the phenomenon.

## Practical use

It helps explain non-monotonic performance after scaling models, adding data, or training longer, and supports jointly examining model capacity, training time, and regularization.

## Evidence and limitations

The results do not imply more data or larger models are generally harmful; the effect depends on the regime, label noise amplifies the peak, and the paper's mechanistic explanations of interpolation thresholds and SGD remain insufficiently verified intuitions.

[Source](https://openai.com/index/deep-double-descent)
