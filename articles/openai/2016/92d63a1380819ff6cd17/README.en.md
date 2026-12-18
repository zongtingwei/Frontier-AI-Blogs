# Generative Models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-06-16

An introductory post on generative models, a branch of unsupervised learning where neural networks trained on large datasets of images, sentences, or sounds generate similar samples, with far fewer parameters than the data forcing networks to internalize its essence. It explains the principles and trade-offs of GANs (adversarial training of generator and discriminator), VAEs (maximizing a lower bound on log-likelihood), and autoregressive models like PixelRNN. The post also introduces five OpenAI projects of the time: Improving GANs (stabilized training, 128x128 ImageNet samples, 21.3% human error rate on CIFAR-10), Improving VAEs (inverse autoregressive flows for parallelizable, more flexible approximate posteriors), InfoGAN (unsupervised disentangled representations via mutual information maximization), VIME curiosity-driven exploration using Bayesian neural networks, and generative adversarial imitation learning (GAIL).

## Practical use

Useful as an introduction to the principles and trade-offs of GANs, VAEs, and PixelRNN, and to related applications such as semi-supervised GAN learning (99.14% accuracy on MNIST with only 10 labeled examples per class), unsupervised representation learning, and exploration in reinforcement learning.

## Evidence and limitations

The content reflects the state of research when the blog was published and does not represent current capabilities. The semi-supervised and imitation learning figures are paper-reported results on benchmark datasets, not validated in real production environments.

[Source](https://openai.com/index/generative-models)
