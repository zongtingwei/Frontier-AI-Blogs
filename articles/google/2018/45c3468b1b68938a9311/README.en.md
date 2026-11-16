# Many Paths to Equilibrium: GANs Do Not Need to Decrease a Divergence at Every Step

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0bd58d03d4e8f56ead1ca9469ebdaed288f081f2aedfe940ca103ea36dc2cbb4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-20

This ICLR 2018 report (Google Brain and DeepMind) challenges the view that GAN training is stepwise divergence minimization. The authors distinguish minimax GANs (M-GAN) from non-saturating GANs (NS-GAN), noting the default implementation in practice is non-saturating. In low-dimensional synthetic experiments (parallel lines, 1-D manifold data), non-saturating GANs converge to the data manifold even where Jensen-Shannon divergence minimization theory predicts failure, and the non-saturating loss shows no vanishing gradients for two distant Gaussians. The report also applies WGAN-GP-style and DRAGAN-style gradient penalties to non-saturating GANs (GAN-GP and DRAGAN-NS), validated on synthetic data (measured by squared Fréchet distance, 1000 random seeds per setting) and on Color MNIST, CelebA, and CIFAR-10 (Inception Score, MS-SSIM diversity, independent Wasserstein critic): both penalties improve stability, reduce hyperparameter sensitivity, and lessen mode collapse. Synthetic experiments used 5 discriminator updates per generator update over 200,000 steps; real-data experiments used 1 discriminator update except WGAN-GP, with penalty coefficient λ=10. The conclusion is that GAN training is better understood as approaching Nash equilibrium via trajectories that need not lower a particular divergence at every step.

## Practical use

Useful for understanding GAN training dynamics and their relation to divergences, and for clarifying whether 'standard GAN' means the minimax or non-saturating version. It also supports applying gradient penalties to non-saturating GANs and provides experimental design and findings on hyperparameter sensitivity (quartile statistics alongside best results).

## Evidence and limitations

Synthetic experiments used linear Gaussian manifolds with known true parameters and shallow discriminators, so conclusions may not generalize to complex high-dimensional real data. Real-data experiments relied on DCGAN/WGAN architectures, Adam (β1=0.5, β2=0.9), and a limited hyperparameter sweep (27 settings each); some non-saturating GAN results are cited from Rosca et al. (2017); WGAN-GP on CIFAR-10 used an architecture differing from the original paper, making Inception Scores not fully comparable; and the report draws no clear conclusion on which gradient penalty is better.

[Source](https://arxiv.org/pdf/1710.08446)
