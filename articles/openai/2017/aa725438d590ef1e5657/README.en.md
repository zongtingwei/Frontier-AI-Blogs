# Attacking machine learning with adversarial examples

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-02-24

This OpenAI blog explains adversarial examples: inputs deliberately crafted to make machine learning models err, such as a panda image perturbed so a classifier labels it a gibbon with high confidence. Citing research available at the time, it notes that adversarial examples can be printed on paper and photographed with a standard smartphone yet still fool classifiers, and can attack widely used reinforcement learning algorithms including DQN, TRPO, and A3C. It describes two then-current defenses (adversarial training and defensive distillation), and explains why gradient masking fails because attackers can train substitute models for transfer attacks.

## Practical use

Readers learn how adversarial attacks operate across image, physical, and RL settings, why weight decay and dropout are not effective defenses, and can use the open-source CleverHans library to test model vulnerability plus available implementations and tutorials for adversarial training.

## Evidence and limitations

Claims about attack effectiveness, printable attacks, and RL algorithm vulnerability cite published research from that time and reflect experimental-setting results. The blog states all tested defenses were non-adaptive and could be bypassed by stronger attackers, so conclusions on defense effectiveness apply only to the methods then available.

[Source](https://openai.com/index/attacking-machine-learning-with-adversarial-examples)
