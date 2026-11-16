# Decoupled Neural Interfaces using Synthetic Gradients

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/542cb34ca82d5e270fa43a1b68df8381cdc054cb330e36c2cd72c98bf6d45515.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-07-03

The paper introduces Decoupled Neural Interfaces (DNI): a local synthetic gradient model M(h), depending only on local activations, predicts downstream error gradients so modules can update without waiting for full forward and backward passes, removing the forward, update, and backward locking problems. For RNNs, DNI replaces the δT=0 approximation at BPTT truncation boundaries, and an auxiliary task predicting future synthetic gradients extends the time span a T=3 DNI+Aux RNN can model from 33 to 59 steps on Copy/Repeat Copy (5 steps without DNI); on Penn Treebank character-level language modeling, T=5 with DNI+Aux reaches 1.35 BPC, matching a vanilla T=20 LSTM while using 58% of the data and 2x faster wall-clock time. On MNIST, a four-layer FCN trains normally with cDNI (label-conditioned DNI) when each layer updates with only 5% probability, and in supplementary experiments a 21-layer FCN reaches 2% error; in a two-RNN system with different update rates, DNI speeds the fast network's updates by a factor of T with accuracy close to end-to-end backprop. The report also presents a unified BP(λ) algorithm geometrically blending synthetic and true gradients, where BP(0) is fully backprop-free and BP(1) is standard backprop.

## Practical use

Explains the principle and implementation of approximating error gradients with local models to break update locking, including BPTT boundary bridging, asynchronous layer training, multi-network communication, and the BP(λ) framework; useful as a methodological reference for asynchronous/distributed training and long-term dependency modeling.

## Evidence and limitations

Experiments are limited to LSTMs (with preliminary vanilla and Leaky RNN checks), small MNIST/CIFAR-10 models, and small tasks like Penn Treebank; label-free DNI underfits and accuracy degrades with depth (CIFAR-10 5-layer FCN: 42% backprop vs 47% DNI), synthetic gradients only roughly align with true gradients, fully unlocked asynchronous training was slightly slower than synchronous in simple settings, and convergence analysis was left to later work (Czarnecki et al., 2017)—the results do not establish general scalability.

[Source](https://arxiv.org/pdf/1608.05343)
