# Using Evolutionary Selection to Train Neural Networks for Self-Driving Cars

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-07-25

Waymo and DeepMind applied Population Based Training (PBT) to self-driving models: networks compete periodically, and weaker members are replaced by descendants that inherit stronger networks' full states with slightly mutated hyperparameters, avoiding training from scratch, while niches and fitness sharing help preserve diversity. In an experiment on a region proposal network for pedestrians, bicyclists, and motorcyclists, PBT reduced false positives by 24% relative to a hand-tuned model while maintaining high recall. Its discovered hyperparameter schedule outperformed Waymo's previous network with half the training time and resources, and PBT used half the computational resources of random parallel search overall.

## Practical use

It offers reusable ideas for optimizing complex metrics under high-recall constraints, reducing manual tuning, and automating hyperparameter search, while highlighting separate validation and evaluation sets and frequent assessment.

## Evidence and limitations

The results came from the collaborators' reported experiment on a specific perception network and do not establish whole-vehicle self-driving safety or on-road performance. Frequent competition required evaluation every 15 minutes using hundreds of distributed machines, and the resource findings may not transfer to other tasks.

[Source](https://deepmind.google/blog/how-evolutionary-selection-can-train-more-capable-self-driving-cars)
