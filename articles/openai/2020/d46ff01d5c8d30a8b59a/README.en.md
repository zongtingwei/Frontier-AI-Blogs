# Image GPT (iGPT): Unsupervised image feature learning with GPT-2 architecture over raw pixel sequences

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-17

OpenAI's blog introduces iGPT, applying the GPT-2 sequence transformer directly to images unrolled into pixel sequences, without convolutions or 2D positional encodings. The model generates coherent image completions and samples, and its features perform strongly on classification benchmarks: iGPT-L linear probing reaches 96.3 on CIFAR-10, 82.8 on CIFAR-100, and 95.5 on STL-10, beating unsupervised methods like SimCLR; on ImageNet, iGPT-XL achieves 72.0% top-1 with 15,360 features, still behind SimCLR's 76.5%. The blog also reports a positive correlation between generation quality and classification accuracy, and discusses semi-supervised low-data CIFAR-10 performance and bias risks.

## Practical use

Useful for understanding the generality of sequence transformers in unsupervised/self-supervised representation learning and the evidence linking generation quality to feature quality; a reference for trading handcrafted domain design for compute when prior knowledge in a new domain is lacking.

## Evidence and limitations

The method is computationally expensive: iGPT-L training requires roughly 2,500 V100-days versus about 70 for similarly performing MoCo; models train only at low resolutions of 32x32, 48x48, and 64x64, convolution-based methods remain more accurate in vision, and the blog explicitly notes these representations were not yet suited for practical vision applications. Generative models may inherit training-data biases, and results are experimental reports from the blog's publication time—accuracy on classification datasets does not equal real-world performance.

[Source](https://openai.com/index/image-gpt)
