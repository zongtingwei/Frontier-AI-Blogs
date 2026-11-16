# Causal Bayesian Networks: A flexible tool to enable fairer machine learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-10-03

This blog explains how Causal Bayesian Networks (CBNs) can be used to analyze unfairness in ML decision systems. Using a hypothetical college admission example, CBNs serve as a visual tool to characterize direct and indirect causal paths through which a sensitive attribute (e.g., gender) influences decisions, distinguishing different unfairness scenarios; as a quantitative tool, path-specific (counterfactual) inference can estimate unfairness along specific causal paths and be used to post-process a trained model's decisions so that it satisfies path-specific counterfactual fairness. The post is based on two papers and mentions the fairness debate around the COMPAS risk assessment tool.

## Practical use

Helps researchers and regulators understand when existing fairness criteria (such as statistical parity and equal false positive/negative rates) may wrongly deem a biased model fair or a harmless model unfair, providing an analytical framework for designing and auditing decision systems.

## Evidence and limitations

The blog notes that determining which unfairness scenario underlies a dataset can be difficult or impossible, requiring expert knowledge plus technical and sociological analysis; it is also limited by accurately identifying the CBN, handling confounders, and performing counterfactual inference in complex settings. The admission example is a simplified hypothetical case, and the results are of research reference value.

[Source](https://deepmind.google/blog/causal-bayesian-networks-a-flexible-tool-to-enable-fairer-machine-learning)
