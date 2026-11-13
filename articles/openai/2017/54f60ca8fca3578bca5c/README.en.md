# PixelCNN++: Improving the PixelCNN with discretized logistic mixture likelihood and other modifications

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-01-19

The article introduces five changes in PixelCNN++: replacing the 256-way softmax over pixel values with a discretized logistic mixture likelihood, modeling whole pixels rather than RGB sub-pixels, adding downsampling, more shortcut connections, and dropout. The authors state these adjustments simplify the architecture and improve training and optimization through different mechanisms. The official report says the implementation achieved then state-of-the-art log-likelihood results on CIFAR-10, with implementation code linked.

## Practical use

Provides concrete directions for reproducing and improving autoregressive image generation models, including output distribution design, multi-scale structural modeling, and optimization adjustments.

## Evidence and limitations

The abstract gives no log-likelihood numbers, training speedup magnitudes, or individual contributions of each change; CIFAR-10 likelihood results are not equivalent to a comprehensive visual quality evaluation.

[Source](https://openai.com/index/pixelcnn-plus-plus)
