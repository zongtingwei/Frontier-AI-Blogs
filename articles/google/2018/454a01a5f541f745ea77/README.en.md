# Learning to Write Drawing Programs That Generate Images

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-27

The study gives a deep reinforcement-learning agent control of a painting program, including strokes, brush size, pressure, and color. It receives an adversarial reward based on a discriminator's ability to distinguish its drawings from real images, learning without human labels or demonstrations to generate MNIST-like digits, reproduce target images, and capture major facial traits such as shape, tone, and hairstyle. Its output is an interpretable sequence of simulated brush actions rather than direct pixels, suggesting possible transfer to similar painting environments.

## Practical use

It provides a training framework for visual program synthesis, interpretable generative models, and tool-using agents, with concrete environment and learned-reward designs.

## Evidence and limitations

The results are mainly demonstrations involving digits, characters, and portraits with limited strokes, without a unified quantitative image-quality evaluation. The authors describe this as only a small step toward flexible program synthesis, not evidence of human-like generalization or communication.

[Source](https://deepmind.google/blog/learning-to-write-programs-that-generate-images)
