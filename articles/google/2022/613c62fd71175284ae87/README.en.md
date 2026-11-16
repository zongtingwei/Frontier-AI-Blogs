# Deep Reinforcement Learning for Tokamak Plasma Control

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-02-16

DeepMind and EPFL's Swiss Plasma Center trained deep reinforcement-learning controllers in simulation and validated them on the TCV tokamak in Lausanne. A single neural network controlled all 19 magnetic coils, keeping plasma stable and shaping it into configurations including snowflake, an ITER-like shape, and a two-plasma droplet achieved for the first time on TCV; changing the requested goal allowed the algorithm to find controllers autonomously. An update adds that the open-source TORAX simulator, released in 2024 and written in JAX, models temperature, density, and electric-current changes in the plasma core to expand controller-training capabilities.

## Practical use

The work demonstrates a training and hardware-validation path for complex physical control when experiments are scarce and simulation is costly, alongside a single-controller design for multiple coils and target shapes and a subsequent simulation tool.

## Evidence and limitations

These are magnetic plasma-control experiments on TCV, not a demonstration of fusion power generation or commercial energy production. Slow simulators and day-to-day hardware variation remained constraints, while broader industrial and scientific applications are predictions.

[Source](https://deepmind.google/blog/accelerating-fusion-science-through-learned-plasma-control)
