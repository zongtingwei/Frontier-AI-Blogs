# Attacking machine learning with adversarial examples

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-02-24

The article explains how adversarial examples—deliberately crafted small input perturbations—trick image classifiers and reinforcement learning policies, including attack instances that remain effective after being printed and photographed. It analyzes the defenses of its time, such as adversarial training, defensive distillation, and gradient masking, arguing that hiding useful gradients does not eliminate misclassification regions and that attackers can still use surrogate models for transfer attacks. The core issue emphasized is whether a defense can withstand an adaptive attacker who knows its mechanisms.

## Practical use

Helps distinguish genuine robustness from apparent security caused merely by attacks being hard to optimize, and serves as a reference for designing evaluations that include black-box transfer and adaptive attacks.

## Evidence and limitations

Judgments about defense effectiveness reflect the research landscape at the article's time of publication; the self-driving road sign risk is a hypothetical scenario, not a verified real-world incident or attack result demonstrated in the article.

[Source](https://openai.com/index/attacking-machine-learning-with-adversarial-examples)
