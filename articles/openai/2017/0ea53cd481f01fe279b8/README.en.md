# Robust Adversarial Inputs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-17

OpenAI used projected gradient descent against an ensemble of classifiers over randomly scaled inputs to generate scale-invariant adversarial examples. Even modifying only pixels in the cat region caused Inception v3 to misclassify a cat image as a desktop computer across multiple scales. Adding random rotations, translations, scales, noise, and mean shifts to the perturbations produced a single adversarial example robust to an entire distribution of transformations. Experiments also showed that a mere 1.002x scaling made the adversarial label fail, indicating that ordinary adversarial examples are fragile under image transformations.

## Practical use

Demonstrates a concrete optimization technique for generating adversarial examples robust to transformations like scaling, useful for evaluating image classifiers under multi-view and multi-scale inputs, and rebutting the claim that self-driving cars are hard to maliciously fool because they capture images from many angles.

## Evidence and limitations

Experiments were digital-image-level studies using Inception v3 trained on ImageNet; the blog does not address actual safety validation of self-driving systems.

[Source](https://openai.com/index/robust-adversarial-inputs)
