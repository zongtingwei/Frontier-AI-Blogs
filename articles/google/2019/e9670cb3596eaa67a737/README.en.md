# Unsupervised Learning: Understanding Data Through Generation and Prediction

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-06-25

The blog describes unsupervised learning as agents learning to understand data itself, addressing sparse human-designed labels and rewards and the tendency of task-specific representations to omit information. It uses AlexNet's transferable visual representations, adversarial training between a GAN generator and discriminator, and autoregressive and arbitrary-part prediction to explain representation learning, connecting generation and prediction to world models, planning, and reasoning. It also explains how sample artifacts can diagnose model understanding and discusses misuse such as deepfakes, alongside detection, public education, and limits on releasing trained models.

## Practical use

It provides a conceptual framework for comparing training signals across supervised, reinforcement, and unsupervised learning, contrasting GAN, autoregressive, and localized-prediction objectives, and examining representation transfer, generative-model debugging, and synthetic-media risks.

## Evidence and limitations

This is a conceptual overview without a common benchmark showing that unsupervised methods generally outperform other paradigms; its discussion of general intelligence and imagination is primarily research motivation. Generated samples still contain bodily or structural anomalies, and the GPT-2 example describes four-horned unicorns, showing that convincing outputs do not imply complete understanding.

[Source](https://deepmind.google/blog/unsupervised-learning-the-curious-pupil)
