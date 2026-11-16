# The Kanerva Machine: A Generative Distributed Memory

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d3ecec951122a9617ad2fa54a8210c640401cae36060e7e232cf2b6f6786b93a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This ICLR 2018 conference paper proposes the Kanerva Machine, an end-to-end trained conditional generative memory system inspired by Kanerva's sparse distributed memory. Memory M is a K×C stochastic matrix with matrix-variate Gaussian distribution and a learnable address matrix A; in the hierarchical model, memory provides data-dependent priors p(z|y,M) for segments, combined with bottom-up perception to form encodings. Exploiting the analytical tractability of linear-Gaussian models, the paper derives Bayesian read/write update rules that optimally trade off preserving old content versus writing new content, supporting per-sample online updates. Experiments on unsupervised Omniglot and CIFAR show that with 64×100 memory and episodes of 32 randomly drawn Omniglot images, the model reaches conditional NLL of 68.3 versus ≤112.7 for a VAE with the same encoder-decoder; a sharp KL divergence drop after ~2000 training steps indicates the model learns to use memory to form more informative priors. Iterative reading improves denoising and sampling, and weight interpolation yields smooth, meaningful images. In the same episode storage-retrieval task, DNC's test loss approached 100 and was sensitive to hyperparameters and initialization (only 2 of 6 runs met the threshold), LRUA failed to pass a loss level of 150, while the Kanerva Machine converged below 70 in all test configurations and generalized to episodes larger than those seen in training.

## Practical use

Useful for researchers in memory-augmented neural networks and generative models: the paper gives a full probabilistic graphical model, an analytically solvable Bayesian memory update derivation (Appendix E), training objectives and implementation details (Appendices C, G), enabling reproduction or new architectures combining classical statistical memory models with deep networks. It also provides a fair comparison protocol against VAE and DNC (Appendix D) that can be reused as an evaluation design.

## Evidence and limitations

Results rest on the authors' own Omniglot and CIFAR unsupervised episode storage tasks; NLL values are variational lower-bound estimates rather than exact likelihoods, and the authors acknowledge that direct comparison of conditional NLL with unconditional generative models (e.g., DRAW) is unfair. Memory updates require O(T³) matrix inversion and O(K²) storage/multiplication for the row covariance U, with parameters dominated by the encoder-decoder; convergence of iterative reading is unproven and only empirically reliable. The DNC comparison controlled settings like interface and output paths but results are limited to that specific task configuration.

[Source](https://arxiv.org/pdf/1804.01756)
