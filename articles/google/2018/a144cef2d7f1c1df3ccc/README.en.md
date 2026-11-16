# Safety-First AI for Autonomous Data Center Cooling

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-17

Google and DeepMind describe a cloud-based AI system that directly controls data center cooling. Every five minutes it reads thousands of sensor values, uses deep neural networks to predict the effects of possible actions, and executes them only after safety constraints and local controls verify them; operators can exit AI control at any time. The blog reports average energy savings of about 30% after several months, with performance improving from a 12% improvement at launch to about 30% over nine months.

## Practical use

Useful as a reference for closed-loop industrial AI design, including uncertainty filtering, two-layer safety verification, human override and constrained optimization.

## Evidence and limitations

The energy figures come from Google data centers and the company’s report; the system operates within deliberately narrow boundaries, so the results cannot be directly generalized to other industrial settings.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/safety-first-ai-autonomous-data-center-cooling-and-industrial-control)
