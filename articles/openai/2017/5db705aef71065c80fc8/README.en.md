# Variational Lossy Autoencoder: Controlling Latent Representations and Improving Density Estimation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/717c685fdd7ed18cae250c226a3d25452f33d12f1aba857c2800aac622d38099.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-03-04

The report explains VAE information preference through bits-back coding: when the decoder can model the data independently, a mismatch between approximate and true posteriors adds coding cost, so even a fully optimized model may ignore latent variables; VLAE therefore restricts the PixelCNN decoder's local receptive field so that the decoder models local texture while latent codes capture long-range structure, and adds an autoregressive flow prior to increase the generative distribution's expressiveness. On statically binarized MNIST, latent information measured by the mean KL term is 19.2 bits per image, versus 37.3 for a VAE with a factorized decoder; test negative log-likelihood is 79.03 on statically binarized MNIST, 78.53 on dynamically binarized MNIST, 90.98 on OMNIGLOT or 89.83 with separate tuning, and 77.36 on Caltech-101 Silhouettes, with binary-image marginal likelihoods estimated using 4096 importance samples. A DenseNet-based VLAE reports 2.95 bits per dimension on CIFAR10, outperforming the other listed variationally trained latent-variable models but not PixelCNN++ at 2.92; reconstruction visualizations show that receptive-field size controls retained shape and color information, although some OMNIGLOT examples lose semantics, indicating that representation quality remains task- and architecture-dependent.

## Practical use

The work offers a concrete design approach for lossy representation learning: control which features enter latent variables through the information available to the decoder, and improve density estimation with an autoregressive flow prior. Its ablations help separate the contributions of the local decoder, latent variables, and learnable prior.

## Evidence and limitations

Experiments cover only two-dimensional images; audio, video, and semi-supervised learning are future directions, with no demonstrated downstream classification benefit or disentanglement of causal factors. The information-preference analysis assumes sufficiently optimized objectives, while training still uses stabilization methods such as free bits; latent-code bit counts measure KL information rather than actual compressed file size, and autoregressive generation is slower than generation with simpler priors and decoders.

[Source](https://arxiv.org/pdf/1611.02731)
