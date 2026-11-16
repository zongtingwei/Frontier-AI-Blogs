# Unsupervised Deep Learning Reveals Semantic Disentanglement in Single Inferotemporal Face-Patch Neurons

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-11-09

The study compared a β-VAE trained on face images with single-neuron responses recorded in primate inferotemporal face patches while the primates viewed the same faces. It found a strong one-to-one correspondence between artificial and real neurons, stronger than for deep classifiers or a hand-crafted face-perception model. β-VAE units encoded attributes such as age, gender, eye size, and smiles; activity from as few as 12 matched neurons could also be passed through the generator to reconstruct novel faces with greater accuracy and visual quality than the comparison generative models.

## Practical use

The work offers a method for comparing artificial models and single-neuron coding through interpretable latent variables, and demonstrates a way to visualize face representations from small amounts of neural activity.

## Evidence and limitations

The findings are limited to the studied face task, primate recordings, and β-VAE comparison setup. The authors only suggest that the visual brain may optimize a disentanglement objective; they do not establish that the brain generally learns through this mechanism.

[Source](https://deepmind.google/blog/unsupervised-deep-learning-identifies-semantic-disentanglement-in-single-inferotemporal-face-patch-neurons)
