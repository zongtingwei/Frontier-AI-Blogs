# An Empirical Analysis of Compute-Optimal Large Language Model Training (Chinchilla)

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-12

This DeepMind blog post describes an empirical study that trains models of various sizes and token counts to estimate the optimal trade-off between model parameters and training data for a given compute budget. The main finding is that large language models of the time were far too large for their compute budget and undertrained on data: with the FLOPs used to train Gopher, a 4x smaller model trained on 4x more data would have been preferable. Accordingly, Chinchilla (70 billion parameters, 1.3 trillion tokens) outperformed Gopher and other larger models on nearly every measured task at equal training compute; the post also predicts that, at PaLM's compute budget, a 140-billion-parameter model trained on 3 trillion tokens would be optimal.

## Practical use

Offers an empirical method and conclusions for choosing model size versus training data under a fixed compute budget, useful for planning large-scale training resource allocation; the analysis that smaller models cut inference cost is directly relevant to deployment decisions.

## Evidence and limitations

Conclusions are based on the compute range and training data of the experiments at the time (the corpus differs from PaLM's, and the post acknowledges this in its prediction); specific projections such as 140 billion parameters/3 trillion tokens are extrapolations from the method, i.e., computational predictions rather than measured results.

[Source](https://deepmind.google/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training)
