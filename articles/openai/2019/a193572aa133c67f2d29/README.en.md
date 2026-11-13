# Implicit generation and generalization methods for energy-based models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-21

The article describes training energy-based models via Langevin dynamics to iteratively optimize the energy of samples, without an explicit generator network, with sample quality improving as more computation is spent at generation time. The authors report experiments on image generation, inpainting, class transformation, and robot dynamics trajectory generation, plus advantages on out-of-distribution data and adversarial perturbation evaluations. Composing two energy models to generate shape-size-position combinations never seen together is presented as preliminary evidence of compositional ability.

## Practical use

Offers a methodological reference for generation-time compute budgets, composing energy functions, and modeling multiple possible futures.

## Evidence and limitations

The arguments for sampling from the true distribution rely on an infinite-time limit, so finite-step sampling does not directly inherit those guarantees. The compositional evidence is preliminary, and the robot work is trajectory generation only, with no physical deployment validation reported.

[Source](https://openai.com/index/energy-based-models)
