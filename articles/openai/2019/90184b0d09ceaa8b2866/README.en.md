# Testing robustness against unforeseen adversaries

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-08-22

The article proposes a method for evaluating model robustness against unforeseen attacks, together with the UAR metric, which compares a model's robustness to a given attack with an adversarially trained defense that had prior knowledge of that attack. The method emphasizes holding out perturbation types different from those used in training and testing across calibrated ranges of perturbation strengths. Experiments show that defense capabilities gained against known perturbations may not transfer and can even weaken performance under other attacks, so the authors recommend broadening attack types rather than only testing common norm-based perturbations.

## Practical use

Provides a concrete framework for evaluating adversarial defenses: hold out attack types, calibrate strength ranges, and set an informed-defense reference, reducing false security from single tests.

## Evidence and limitations

UAR is a relative metric measured against a reference defense, so a score near 100 does not mean absolute safety; conclusions depend on the tested attacks and strength ranges and cannot cover all real-world attacks.

[Source](https://openai.com/index/testing-robustness)
