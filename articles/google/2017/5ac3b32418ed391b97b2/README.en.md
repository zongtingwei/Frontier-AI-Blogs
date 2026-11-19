# The Predictron: End-To-End Learning and Planning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/03aa55a138305a9fa169bae016c01d73c8734217dddfcc9f831d8a0e304fcf3e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-07-20

A DeepMind technical report (David Silver, Hado van Hasselt, et al.) introduces the Predictron architecture, which integrates model learning and planning into a single end-to-end training pipeline. Its internal model is a fully abstract Markov reward process (MRP); each forward pass unrolls multiple imagined planning steps, accumulating internal rewards and value estimates across depths (k-step preturns), aggregated via learnable lambda weights into an overall lambda-preturn, trained so the accumulated value approximates the true value function; consistency updates also enable semi-supervised learning from unlabeled samples without environment labels. Experiments on procedurally generated random mazes (13x13 trajectory prediction, 20x20 connectivity prediction) and a Mujoco-based pool/billiards simulator (280 generalized value functions), learning directly from pixels, show the full (r, gamma, lambda)-predictron consistently outperforms feedforward, recurrent, and ResNet variants on both domains and is more robust to depth choice; in a parameter-matched comparison, a 32-node Predictron (1.27M parameters) beats a deep network with roughly 4x the parameters (4.85M). Depth analysis shows the model adaptively adjusts its 'thinking depth' for different prediction types and discount factors; in a decision experiment, using the Predictron to select initial conditions scored 27 pots over 50 games versus 10 for a convolutional network of equal depth.

## Practical use

Useful for readers studying how fully abstract internal models combine with end-to-end planning: the report provides complete k-step and lambda-accumulator formulas, consistency loss, learning-update derivations, plus appendix network structures, Adam hyperparameters (learning rate 0.001, batch size 100), and domain details, enabling reproduction or extension to control settings (e.g., as a Q-network).

## Evidence and limitations

Experiments cover only two simulated prediction domains (maze and billiards), both MRP settings with no control actions; control settings and abstract internal MDPs are proposed but unverified future directions. The decision experiment (27 vs. 10 pots) was measured only over a given set of 128 angles and two speeds, a limited scale, and prediction accuracy/architecture comparisons use median RMSE over five random seeds, without real robots or complex pixel-level environments.

[Source](https://arxiv.org/pdf/1612.08810)
