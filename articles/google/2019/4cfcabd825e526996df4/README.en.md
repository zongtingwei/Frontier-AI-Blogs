# Identifying and Eliminating Bugs in Learned Predictive Models

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-28

The blog defines a deep-learning bug as behavior that deviates from an intended specification and presents three approaches: adversarial testing, robust training for specification consistency, and formal verification. Some seemingly robust models achieve essentially 0% adversarial accuracy under strong attacks; two RL adversarial-testing methods reduce failures that once took days to find, or might have remained hidden, to minutes, and reveal that 3D navigation agents with average human-level performance can still fail completely on simple mazes. Interval bound propagation lowers provable error rates on MNIST and CIFAR-10, while optimization- and duality-based verification uses cutting planes to tighten bounds.

## Practical use

It offers practical directions for high-stakes model evaluation beyond average random-test metrics: actively searching for rare failures, incorporating specification bounds into training, and formally guaranteeing output properties when bounds can be computed.

## Evidence and limitations

Testing can find counterexamples but cannot guarantee a specification for every input; the formal method is sound but incomplete and may fail to prove a true property when its bounds are insufficiently tight. Results concern specific models, tasks, and datasets of the time, while scalable verification of large modern networks and complex real-world specifications remained open problems.

[Source](https://deepmind.google/blog/identifying-and-eliminating-bugs-in-learned-predictive-models)
