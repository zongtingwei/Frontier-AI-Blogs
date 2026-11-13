# Robust Adversarial Inputs

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-17

The article demonstrates adversarial images that fool classifiers across multiple scales and viewpoints, exemplified by a cat image misclassified as a computer by Inception v3 when ordinary perturbations can fail under slight rescaling. The researchers extended the optimization objective to an ensemble of classifiers over randomly transformed inputs, so one perturbation remains adversarial at multiple scales. After adding rotations, translations, noise, and mean shifts, the authors report the example remained adversarial under randomly drawn instances of these transformations at test time.

## Practical use

A reference for vision model security evaluation: test perturbations specifically optimized to persist across input transformations, rather than only single-viewpoint attacks.

## Evidence and limitations

The article mainly shows image classification examples tested within the chosen transformation distribution. It does not validate attacks on real autonomous driving systems or in all physical environments.

[Source](https://openai.com/index/robust-adversarial-inputs)
