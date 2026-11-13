# Improving GANs using optimal transport

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-15

The abstract introduces OT-GAN, which trains generative models by minimizing a 'mini-batch energy distance' between the generator and data distributions. This distance combines optimal transport in primal form with the energy distance in an adversarially learned feature space and provides unbiased mini-batch gradients. The authors report it is more stable during large-batch training and achieved state-of-the-art results at the time on several image generation benchmarks.

## Practical use

Provides methodological leads on distribution distances, gradient estimation, and training stability for generative models.

## Evidence and limitations

The page does not list specific datasets, evaluation metrics, or experimental numbers. The stability claim is tied to large-batch training conditions and cannot be extended to small-batch performance or computational efficiency.

[Source](https://openai.com/index/improving-gans-using-optimal-transport)
