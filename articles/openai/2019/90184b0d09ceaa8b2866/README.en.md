# Testing robustness against unforeseen adversaries

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-08-22

This blog covers OpenAI's three-step evaluation method: test models on multiple distortion types dissimilar to training (e.g., L1, L2-JPEG, Elastic, Fog), use a wide range of distortion sizes calibrated with a strong model, and compute a UAR score using adversarially trained models as a baseline. Results show that robustness to a known distortion generally does not transfer to unseen distortions and may even reduce it.

## Practical use

Useful for designing adversarial robustness evaluations: avoid testing only L∞ or L2 distortions, and use the code package's attack implementations, pretrained models, and calibrated distortion sizes to compare models against strong defenses that know the attack type via UAR scores.

## Evidence and limitations

Conclusions are based on experiments with image classifiers and the listed distortion types; a UAR near 100 only indicates parity with adversarial training defenses aware of that attack, which is a demanding target, and the blog presents no models achieving this level.

[Source](https://openai.com/index/testing-robustness)
