# Adversarial attacks on neural network policies

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-02-08

The study extends adversarial example attacks from classification to neural network policies in reinforcement learning, examining test performance when an attacker applies small perturbations to the policy's raw input. The authors analyze a class of attacks in both white-box and black-box settings across tasks and training algorithms, reporting significant performance degradation in all tested policies, even when perturbations were imperceptible to humans.

## Practical use

It suggests that reinforcement learning evaluation should cover cases where observations are maliciously perturbed, rather than judging policy reliability only by reward in normal environments.

## Evidence and limitations

The threat model assumes the attacker can modify raw inputs, and the study covers only one class of attacks and the tested tasks. The abstract gives no perturbation thresholds, specific algorithm list, or magnitude of degradation.

[Source](https://openai.com/index/adversarial-attacks-on-neural-network-policies)
