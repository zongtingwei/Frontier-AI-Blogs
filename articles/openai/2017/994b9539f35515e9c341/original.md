# Nonlinear computation in deep linear networks

Source: https://openai.com/index/nonlinear-computation-in-deep-linear-networks

# Nonlinear computation in deep linear networks

![Nonlinear Computation In Deep Linear Networks](https://images.ctfassets.net/kftzwdyauwt9/d72e3623-cc94-46b3-d27c0c03592d/96cdff076f5580f9b954e310dc908ea2/image-63.webp?w=3840&q=90&fm=webp)

We’ve shown that deep linear networks—as implemented using floating-point arithmetic—are not actually linear and can perform nonlinear computation. We used [evolution strategies](https://openai.com/index/nonlinear-computation-in-linear-networks/#ES) to find parameters in linear networks that exploit this trait, letting us solve non-trivial problems.

Neural networks consist of stacks of a linear layer followed by a nonlinearity like tanh or rectified linear unit. Without the nonlinearity, consecutive linear layers would be in theory mathematically equivalent to a single linear layer. So it’s a surprise that floating point arithmetic is nonlinear enough to yield trainable deep networks.

## Background

Numbers used by computers aren’t perfect mathematical objects, but approximate representations using finite numbers of bits. Floating point numbers are commonly used by computers to represent mathematical objects. Each floating point number is represented by a combination of a fraction and an exponent. In the IEEE’s float32 standard, 23 bits are used for the fraction and 8 for the exponent, and one for the sign.

![Single-precision floating-point format](https://images.ctfassets.net/kftzwdyauwt9/51b46f4b-7d8e-48a0-1a8f685c15fe/c24733ff3e972fca5b2dcd755c924392/image2.png?w=3840&q=90&fm=webp)

Image Credit: [Wikipedia(opens in a new window)](https://en.wikipedia.org/wiki/Single-precision_floating-point_format)

As a consequence of these conventions and the binary format used, the smallest normal non-zero number (in binary) is *1.0..0 x 2^-126*, which we refer to as *min* going forward. However, the next representable number is *1.0..01 x 2^-126*, which we can write as *min + 0.0..01 x 2^-126*. It is evident that the gap between the 2nd number is by a factor of 2^20 smaller than gap between 0 and min. In float32, when numbers are smaller than the smallest representable number they get mapped to zero. Due to this ‘underflow’, around zero all computation involving floating point numbers becomes nonlinear.

An exception to these restrictions is [denormal numbers(opens in a new window)](https://en.wikipedia.org/wiki/Denormal_number), which can be disabled on some computing hardware. While the GPU and cuBLAS have denormals enabled by default, TensorFlow builds all its primitives with denormals off (with the `ftz=true` flag set). This means that any non-matrix multiply operation written in TensorFlow has an implicit non-linearity following it (provided the scale of computation is near 1e-38).

So, while in general the difference between any “mathematical” number and their normal float representation is small, around zero there is a large gap and the approximation error can be very significant.

![Image1](https://images.ctfassets.net/kftzwdyauwt9/86221d5b-7469-4ee6-8d1e713769d5/668439144daf11b05a7f7ad84b799310/image1.png?w=3840&q=90&fm=webp)

This can lead to some odd effects where the familiar rules of mathematics stop applying. For instance, $(a + b) \times c$ becomes unequal to a $\times c + b \times c$

For example if you set $a = 0.4 \times min$, $b = 0.5 \times min$, and $c = 1 / min$.

Then: $(a+b) \times c = (0.4 \times min + 0.5 \times min) \times 1 / min = (0 + 0) \times 1 / min = 0$.However: $(a \times c) + (b \times c) = 0.4 \times min / min + 0.5 \times min \times 1 / min = 0.9$.

In another example, we can set $a = 2.5 \times min$, $b = -1.6 \times min$, and $c = 1 \times min$.

Then: $(a+b) + c = (0) + 1 \times min = min$.However: $(b+c) + a = (0 \times min) + 2.5 \times min = 2.5 \times min$.

At this smallest scale the fundamental addition operation has become nonlinear!

## Exploiting Nonlinearities with Evolution Strategies

We wanted to know if this inherent nonlinearity could be exploited as a computational nonlinearity, as this would let deep linear networks perform nonlinear computations. The challenge is that modern differentiation libraries are blind to these nonlinearities at the smallest scale. As such, it would be difficult or impossible to train a neural network to exploit them via backpropagation.

We can use [evolution strategies (ES)(opens in a new window)](https://blog.openai.com/evolution-strategies/) to estimate gradients without having to rely on symbolic differentiation. Using ES we can indeed exploit the near-zero behavior of float32 as a computational nonlinearity. When trained on MNIST a deep linear network trained via backpropagation achieves a training accuracy of 94% and a testing accuracy of 92%. In contrast, the same linear network can achieve >99% training and 96.7% test accuracy when trained with ES and ensuring that the activations are sufficiently small to be in the nonlinear range of float32. This increase in training performance is due to ES exploiting the nonlinearities in the float32 representation. These powerful nonlinearities allow any layer to generate novel features which are nonlinear combinations of lower level features. Here is the network structure:

Beyond MNIST, we think other interesting experiments could be extending this work to recurrent neural networks, or to exploit nonlinear computation to improve complex machine learning tasks like language modeling and translation. We’re excited to explore this capability with our fellow researchers.

## Author

## Related articles

[View all](https://openai.com/news/)
