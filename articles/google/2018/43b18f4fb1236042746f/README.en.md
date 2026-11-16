# AutoML Vision Identifies Ramen by Shop

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-04-02

Data scientist Kenji Doi uploaded 48,000 labeled photos from Ramen Jiro locations to AutoML Vision to identify each bowl's source among 41 shops. Advanced mode trained automatically for about 24 hours and reached 94.5 percent accuracy; a faster, less accurate basic mode produced a model in about 18 minutes. The blog says automation can reduce architecture searches and tuning, while Doi hypothesized that subtle differences in meat cuts or topping arrangement may drive predictions.

## Practical use

The example supplies concrete image volume, training time, and accuracy figures for assessing the workflow and experimental cost of low-code, fine-grained image classification.

## Evidence and limitations

The result comes from one restaurant chain, without independent external testing or evidence of generalization across locations or time. The features used by the model remained unverified hypotheses, and 94.5 percent accuracy should not be extrapolated to other tasks.

[Source](https://blog.google/innovation-and-ai/products/noodle-machine-learning-can-identify-ramen-shop)
