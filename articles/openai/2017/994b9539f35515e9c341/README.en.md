# Nonlinear Computation in Deep Linear Networks

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-29

The article shows that, under specific floating-point operations and extremely small numerical ranges, a theoretically linear deep network can exploit numerical effects like underflow to perform nonlinear computation. Because automatic differentiation struggles to capture these effects, the authors use evolution strategies to search parameters, letting activations enter float32's nonlinear near-zero region. They report MNIST test accuracy rising from 92% with backpropagation to 96.7% with this method, and training accuracy above 99%.

## Practical use

Reminds researchers to examine gaps between mathematical models and numerical implementations, and provides a concrete case for studying floating-point behavior, gradient-free optimization, and experimental reproducibility.

## Evidence and limitations

The results depend on extremely small activations and particular floating-point settings. MNIST results do not show general-task benefits; extensions such as language modeling remain speculative in the article.

[Source](https://openai.com/index/nonlinear-computation-in-deep-linear-networks)
