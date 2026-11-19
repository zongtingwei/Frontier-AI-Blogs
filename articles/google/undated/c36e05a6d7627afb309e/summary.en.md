---
article_id: c36e05a6d7627afb309e
source_content_hash: 87e2e22e43fd9cc7db9fc7443cdd11a22c5d4b4eedc35525894ac3c22e4fcf4f
source_summary_hash: b2d7e1816a186bf5b82361d92d8510e309aa3b8e47943b34e595cd136cf1df6f
generated_at: '2026-11-19T05:51:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Synthesizing Programs for Images using Reinforced Adversarial Learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:52:19+00:00'
  input_hash: e48895cf07f4381cc254953f0a464d7c23ac4262013bec7ffb741c17e3dbad1d
---

# Synthesizing Programs for Images using Reinforced Adversarial Learning (SPIRAL)

SPIRAL is an adversarially trained reinforcement learning agent that generates drawing programs executed by a graphics engine to explain and generate images, with no paired program-image supervision. It uses the Wasserstein discriminator output as reward, is trained distributedly with IMPALA (up to 64 actors), and uses an LSTM policy with an autoregressive action decoder in libmypaint and a MuJoCo-based 3D scene environment, with training images resized to 64×64. Experiments on MNIST, OMNIGLOT, CELEBA, and MuJoCo Scenes show recognizable handwritten strokes and stroke-based face reconstructions, plus recovery of object count, position, size, and color; the discriminator reward significantly outperforms direct pixel L2 optimization (which fails without auxiliary rewards), SPIRAL solves MuJoCo Scenes in a single forward pass where blocked MCMC inference fails after thousands of evaluations, and the agent generalizes somewhat to out-of-domain line drawings, with a 'blind' variant still producing plausible reconstructions.

## Practical use

Demonstrates a scalable inverse-graphics training paradigm without paired supervision; useful concrete reference for program synthesis, discriminator rewards instead of pixel distances, and distributed RL (IMPALA scaling), including action space design, auxiliary reward settings, and hyperparameters (PBT, replay buffer).

## Evidence and limitations

Per the 2018 report, reconstructions are blurry, CELEBA suffers credit assignment when strokes are occluded by later strokes, exploration relies only on entropy regularization (authors note stronger search is needed), and the blind mode degrades. MuJoCo Scenes is a synthetic dataset of at most five simple objects, untested in richer real scenes.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/learning-to-write-programs-that-generate-images/SPIRAL.pdf)
