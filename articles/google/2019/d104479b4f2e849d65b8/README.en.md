# ReQueST Learns Human Objectives by Evaluating Hypothetical Behaviors

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-13

ReQueST addresses safe reinforcement-learning exploration with unknown unsafe states. It trains an initial-state generative model and a forward dynamics model on off-policy data, then uses trajectory optimization to synthesize four types of hypothetical behaviors: maximizing reward uncertainty, maximizing or minimizing predicted reward, and maximizing novelty. A user labels these behaviors to train a reward model, after which a model-predictive-control agent is deployed. In experiments with simulated users, it learned to detect unsafe states without visiting them, corrected reward hacking before deployment, achieved a 0% crash rate in the 2D navigation test, and outperformed adapted baselines in image-based Car Racing.

## Practical use

It provides a concrete combination of hypothetical-query synthesis, reward modeling, and model-based planning, with released code for research on safe exploration and experimental replication.

## Evidence and limitations

The evidence is limited to simulated users and simulated environments with relatively simple dynamics. The method depends on initial-state and dynamics models that can be difficult to acquire; the optimal trade-off between realism and informativeness and the usefulness of each query type vary by domain and data volume. Real physical systems were not tested.

[Source](https://deepmind.google/blog/learning-human-objectives-by-evaluating-hypothetical-behaviours)
