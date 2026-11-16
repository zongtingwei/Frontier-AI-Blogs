# Safety-first AI for autonomous data centre cooling and industrial control

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-17

This blog describes how DeepMind and Google upgraded their earlier AI cooling recommendation system to direct control: every five minutes, cloud-based AI pulls sensor snapshots, uses deep neural networks to predict how candidate actions affect future energy consumption, and selects energy-minimizing actions under safety constraints, verified by the local control system before implementation. According to the official report, the system delivered consistent average energy savings of around 30 percent after a few months, improving from 12 to about 30 percent over nine months.

## Practical use

Documents the safety design of an industrial AI control system, including uncertainty estimation, two-layer verification, and the ability to exit AI control mode at any time—useful as a reference case for similar control applications.

## Evidence and limitations

Energy savings figures are Google's official reports at the time; the system's optimization boundaries were deliberately narrowed for safety. Results cover data centre cooling only, with no validation in other industrial settings reported.

[Source](https://deepmind.google/blog/safety-first-ai-for-autonomous-data-centre-cooling-and-industrial-control)
