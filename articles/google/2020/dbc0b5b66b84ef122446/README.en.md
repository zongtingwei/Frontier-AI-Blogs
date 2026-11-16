# Improving Google Maps ETA Prediction with Graph Neural Networks

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-09-03

The blog explains that DeepMind and Google Maps grouped adjacent road segments into Supersegments, represented segments as nodes and consecutive or intersection connections as edges, and used one Graph Neural Network to process road subgraphs of varying sizes for spatiotemporal reasoning. The organizations report up to 50% improvements in real-time ETA accuracy in cities including Berlin and Jakarta, and error reductions sometimes exceeding 50% in Taichung; production work also used MetaGradients to adapt the learning rate and a multi-loss objective to improve generalization.

## Practical use

It offers a scalable graph-based approach to traffic prediction and documents engineering issues involving variable-length graphs, message passing, training instability, multiple objectives, and production deployment.

## Evidence and limitations

The improvements are self-reported by the partners, without a complete dataset, comparative experiments, or city-by-city results in the blog; using MetaGradient to vary the multi-component loss during training remained an early exploration, not a demonstrated deployed gain.

[Source](https://deepmind.google/blog/traffic-prediction-with-advanced-graph-neural-networks)
