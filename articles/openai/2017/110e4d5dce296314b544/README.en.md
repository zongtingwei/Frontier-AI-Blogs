# Estimating Log-Likelihoods and Quantitatively Evaluating Decoder-Based Generative Models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/9bdde56fcb855b00f21930b2ae585cf9f3c806e14d33dc5ed0b865620d1916b4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-06-06

The report proposes annealed importance sampling (AIS) for evaluating decoder-based generative models, estimating log-likelihoods through intermediate distributions connecting the prior and posterior with Hamiltonian Monte Carlo transitions and checking errors using bidirectional Monte Carlo (BDMC) on model-generated data; a fixed-variance spherical Gaussian observation model makes likelihoods defined for GANs and GMMNs. MNIST experiments compare two sizes each of VAE, GAN, and GMMN, generally using 16 independent chains and 10000 intermediate distributions, with tabulated test log-likelihoods of approximately 991, 627, and 593 nats for VAE-50, GAN-50, and GMMN-50, respectively, while KDE both underestimates scores and misranks some models; on binary MNIST, encoder-initialized AIS obtains similar estimates with about one-tenth as many intermediate distributions. Training–test gaps indicate less overfitting in the tested GANs and GMMNs than in the VAEs, while approximate posterior reconstructions suggest that the former two omit some fine-grained modes, but BDMC error bounds are validated only on simulated data and do not directly guarantee estimation accuracy on real test data.

## Practical use

The work provides a likelihood-evaluation approach that can be checked for accuracy when comparing generative models. It also shows how training curves and posterior reconstructions can help distinguish estimator bias, encoder overfitting, and omitted modes when designing evaluations.

## Evidence and limitations

Experiments cover only MNIST and selected fully connected architectures, and the fixed spherical Gaussian observation model limits the comparison scope, so scores cannot be compared directly with those using more flexible observation models. The main text states that five of six models have BDMC gaps below 1 nat, but Table 2 lists two models other than GAN-50 slightly above 1 nat; log-likelihood alone also cannot fully assess generation quality.

[Source](https://arxiv.org/pdf/1611.04273)
