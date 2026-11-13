# A connection between generative adversarial networks, inverse reinforcement learning, and energy-based models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-11

Starting from the shared mechanism of learning cost functions, the article shows that certain inverse reinforcement learning (IRL) methods are mathematically equivalent to GANs: specifically, the sampling algorithm of maximum entropy IRL and GANs where a computable generator density is fed to the discriminator as an extra input. Since maximum entropy IRL is also a special case of energy-based models, the authors further discuss viewing GANs as algorithms for training energy-based models, hoping to foster method exchange among the three fields.

## Practical use

It offers a theoretical perspective for comparing the training objectives of generative modeling and imitation learning, and can serve as a research reference for exploring more stable, scalable algorithms.

## Evidence and limitations

The equivalences hold only for specific algorithms and under conditions such as a computable generator density, and cannot be generalized to all GAN and IRL methods. The abstract provides no experimental results on stability or scalability gains.

[Source](https://openai.com/index/a-connection-between-generative-adversarial-networks-inverse-reinforcement-learning-and-energy-based-models)
