# Introducing Activation Atlases

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-06

OpenAI and Google researchers jointly developed activation atlases, which extend feature visualization beyond individual neurons to the space of joint representations by aggregating large numbers of neuron interaction examples. Using this tool, they found spurious correlations in image classification: the model used noodles as a cue for woks, and adding noodles to an image corner made it misclassify with 45% probability in the described experiment. This demonstrates the potential of interpretability tools to locate model weaknesses.

## Practical use

Offers a concrete approach for auditing vision models: examine joint features first, then propose testable failure mechanisms, and verify with image modifications whether the model relies on irrelevant cues.

## Evidence and limitations

Results come from the specific visual model and attack experiment described in the article, and the attack success rate cannot be generalized to other models. The analogy to fairness issues is structural only, not a validated bias-detection capability.

[Source](https://openai.com/index/introducing-activation-atlases)
