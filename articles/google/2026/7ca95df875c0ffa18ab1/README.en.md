# CANOS-PST and CANOS-Switch Use Millisecond-Scale Computation to Relieve Grid Congestion

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

DeepMind introduced two physics-constrained models that combine graph neural networks with an embedded differentiable power-flow solver to predict phase-shifting transformer settings and substation switch states, respectively. In synthetic tests based on realistic U.S. transmission networks and ARPA-E data, CANOS-PST reduced total line overloads by 31%, matching a traditional optimizer while running two to three orders of magnitude faster. CANOS-Switch reduced overloads by 21%, exceeding a fast approximate solver's 10% and approaching a slower accurate optimizer's 20%.

## Practical use

The methods provide a research reference for rapidly screening large numbers of power-flow-control and topology options and for assessing whether congestion would limit proposed renewable-energy projects.

## Evidence and limitations

The results come only from simulations on synthetic networks and do not demonstrate live operational benefits or realized cost or clean-energy improvements. The models control equipment separately; deployment would require joint-control extensions, expert evaluation, rigorous offline testing, and comparisons with live operations.

[Source](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion)
