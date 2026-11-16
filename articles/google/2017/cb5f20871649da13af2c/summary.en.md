---
article_id: cb5f20871649da13af2c
source_content_hash: 9948fdd77d4a35166dc0d0aa4ccd8dd4cc62b749deccfe97d7bcc74b4fb50eca
source_summary_hash: 3e711e3004099c4185aa589e7ad5bf0eadd680a6e8431d691c636ae67cb97e3e
generated_at: '2026-11-16T15:51:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We ran 100 experiments with different values of
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: ade8fcbd5fcadef5c61f3c2c5d6197ea45b888fbb35260be98b7cd359ae677b0
---

# Decoupled Neural Interfaces using Synthetic Gradients

The paper introduces Decoupled Neural Interfaces (DNI): a local synthetic gradient model M(h), depending only on local activations, predicts downstream error gradients so modules can update without waiting for full forward and backward passes, removing the forward, update, and backward locking problems. For RNNs, DNI replaces the δT=0 approximation at BPTT truncation boundaries, and an auxiliary task predicting future synthetic gradients extends the time span a T=3 DNI+Aux RNN can model from 33 to 59 steps on Copy/Repeat Copy (5 steps without DNI); on Penn Treebank character-level language modeling, T=5 with DNI+Aux reaches 1.35 BPC, matching a vanilla T=20 LSTM while using 58% of the data and 2x faster wall-clock time. On MNIST, a four-layer FCN trains normally with cDNI (label-conditioned DNI) when each layer updates with only 5% probability, and in supplementary experiments a 21-layer FCN reaches 2% error; in a two-RNN system with different update rates, DNI speeds the fast network's updates by a factor of T with accuracy close to end-to-end backprop. The report also presents a unified BP(λ) algorithm geometrically blending synthetic and true gradients, where BP(0) is fully backprop-free and BP(1) is standard backprop.

## Practical use

Explains the principle and implementation of approximating error gradients with local models to break update locking, including BPTT boundary bridging, asynchronous layer training, multi-network communication, and the BP(λ) framework; useful as a methodological reference for asynchronous/distributed training and long-term dependency modeling.

## Evidence and limitations

Experiments are limited to LSTMs (with preliminary vanilla and Leaky RNN checks), small MNIST/CIFAR-10 models, and small tasks like Penn Treebank; label-free DNI underfits and accuracy degrades with depth (CIFAR-10 5-layer FCN: 42% backprop vs 47% DNI), synthetic gradients only roughly align with true gradients, fully unlocked asynchronous training was slightly slower than synchronous in simple settings, and convergence analysis was left to later work (Czarnecki et al., 2017)—the results do not establish general scalability.

[Source](https://arxiv.org/pdf/1608.05343)
