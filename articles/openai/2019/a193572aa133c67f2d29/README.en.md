# Implicit Generation and Generalization Methods for Energy-Based Models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-21

This OpenAI blog describes progress on stable and scalable training of energy-based models (EBMs). Sampling uses iterative refinement based on Langevin dynamics, and at low temperatures sample quality can compete with GANs while retaining the mode-coverage characteristics of likelihood-based models. Experiments show EBMs can generate images and perform image completion and inter-class morphing, produce stable multi-step robot dynamics trajectories with diverse futures, outperform Flow and autoregressive likelihood models on out-of-distribution classification tests, and conditional EBM classifiers generalize well to adversarial perturbations.

## Practical use

Readers learn EBM sampling mechanisms, the advantages and disadvantages relative to GANs/VAEs/Flows (adaptive compute time, not constrained by a generator network, composable via product of experts), and practical training lessons that can guide choice of generative modeling approaches and research.

## Evidence and limitations

Sample quality comparisons are qualitative without quantitative metrics; adversarial generalization conclusions are limited to the tested datasets. The blog's empirical observations are presented as preliminary evidence whose correctness the authors explicitly state they are uncertain about, and compositional experiments cover only initial synthesis of shape, size, and position.

[Source](https://openai.com/index/energy-based-models)
