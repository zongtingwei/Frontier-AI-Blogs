# On the quantitative analysis of decoder-based generative models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-14

Models like VAEs and GANs can produce realistic samples, but their log-likelihoods are hard to estimate, so judging them by sample appearance alone can be misleading. The authors propose using Annealed Importance Sampling to evaluate log-likelihoods of decoder-based models, and validate the estimates with a bidirectional Monte Carlo method. They then analyze model performance, the effectiveness of existing estimators, the degree of overfitting, and whether important modes of the data distribution are missed, and provide code for evaluation.

## Practical use

Offers a quantitative approach to evaluating generative models beyond visual sample inspection, helping researchers distinguish between generation quality, reliability of probability estimates, and coverage of the data distribution.

## Evidence and limitations

Only the abstract is available, without specific model comparison results, estimation errors, or computational costs, so no conclusion can be drawn about whether any class of generative models is generally better.

[Source](https://openai.com/index/on-the-quantitative-analysis-of-decoder-based-generative-models)
