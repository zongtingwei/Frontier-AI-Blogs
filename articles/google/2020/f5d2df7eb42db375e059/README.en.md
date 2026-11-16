# Modeling and Understanding Glassy Dynamics with Graph Neural Networks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-04-06

The study represented particles in simulated three-dimensional glasses as nodes, connected neighbors within two particle diameters, and typically used seven edge-and-node updates to predict particle mobilities across temperatures and time horizons. Correlation with simulated ground truth was 96% at very short timescales and remained 64% at the glass relaxation time, a 40% improvement over the previous state of the art; particle-shell perturbations further showed that low-temperature, long-term predictions used more distant neighborhoods.

## Practical use

It presents a permutation-invariant, locally relational glass model and uses network sensitivity to estimate interaction distances, offering a reference for prediction and mechanism studies in other many-body physical systems.

## Evidence and limitations

The evidence comes from computer simulations rather than wet experiments on materials; the machine-learned correlation length cannot be directly converted into a measurable physical quantity and only supports, rather than settles, the interpretation of growing spatial correlations near the glass transition.

[Source](https://deepmind.google/blog/towards-understanding-glasses-with-graph-neural-networks)
