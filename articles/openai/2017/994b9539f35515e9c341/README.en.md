# Nonlinear computation in deep linear networks

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-29

The post explains that float32 underflow maps numbers below roughly 1e-38 to zero near the smallest representable value, so a deep linear network that is theoretically equivalent to a single layer becomes effectively nonlinear in floating-point implementation. Because backpropagation cannot exploit this smallest-magnitude nonlinearity, the authors used evolution strategies (ES) to estimate gradients and trained the network to push activations small enough to enter the nonlinear regime, reaching over 99% training accuracy and 96.7% test accuracy on MNIST, versus 94% training and 92% test for the same linear network trained with ordinary backpropagation. At the time, the post mentioned the idea of extending the approach to recurrent networks and tasks like language modeling and translation.

## Practical use

It helps readers understand how underflow near zero in floating-point arithmetic introduces implicit nonlinearity, and notes that TensorFlow defaults to ftz=true (disabling denormals), which makes non-matrix-multiply operations implicitly nonlinear. It can serve as a reference when studying numerical precision and optimization methods such as ES, which does not require symbolic differentiation.

## Evidence and limitations

The experiments were limited at the time to MNIST and the authors' given network architecture, run in a float32 environment with underflow enabled. Whether denormals are enabled varies by hardware and framework, the effect depends on activations being controlled to a sufficiently small magnitude, and the extension to recurrent networks and other tasks was only a proposal in the post, without experimental evidence.

[Source](https://openai.com/index/nonlinear-computation-in-deep-linear-networks)
