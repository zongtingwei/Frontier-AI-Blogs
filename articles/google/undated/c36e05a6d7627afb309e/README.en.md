# Synthesizing Programs for Images using Reinforced Adversarial Learning (SPIRAL)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/606015a42cfd73df65bc4e6734d0a8e2967a8fbdb6c815d9129918b22851a153.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

SPIRAL is an adversarially trained reinforcement learning agent that generates drawing programs executed by a graphics engine to explain and generate images, with no paired program-image supervision. It uses the Wasserstein discriminator output as reward, is trained distributedly with IMPALA (up to 64 actors), and uses an LSTM policy with an autoregressive action decoder in libmypaint and a MuJoCo-based 3D scene environment, with training images resized to 64×64. Experiments on MNIST, OMNIGLOT, CELEBA, and MuJoCo Scenes show recognizable handwritten strokes and stroke-based face reconstructions, plus recovery of object count, position, size, and color; the discriminator reward significantly outperforms direct pixel L2 optimization (which fails without auxiliary rewards), SPIRAL solves MuJoCo Scenes in a single forward pass where blocked MCMC inference fails after thousands of evaluations, and the agent generalizes somewhat to out-of-domain line drawings, with a 'blind' variant still producing plausible reconstructions.

## Practical use

Demonstrates a scalable inverse-graphics training paradigm without paired supervision; useful concrete reference for program synthesis, discriminator rewards instead of pixel distances, and distributed RL (IMPALA scaling), including action space design, auxiliary reward settings, and hyperparameters (PBT, replay buffer).

## Evidence and limitations

Per the 2018 report, reconstructions are blurry, CELEBA suffers credit assignment when strokes are occluded by later strokes, exploration relies only on entropy regularization (authors note stronger search is needed), and the blind mode degrades. MuJoCo Scenes is a synthetic dataset of at most five simple objects, untested in richer real scenes.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/learning-to-write-programs-that-generate-images/SPIRAL.pdf)
