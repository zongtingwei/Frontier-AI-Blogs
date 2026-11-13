# On first-order meta-learning algorithms

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-08

This work studies how to learn parameter initializations that are easy to fine-tune using only first-order derivatives, enabling rapid adaptation to unseen tasks from the same distribution. The analyzed family of algorithms includes first-order MAML, and it proposes Reptile: repeatedly sampling tasks, training the model, then moving the initialization toward the trained weights. The authors report results on few-shot classification benchmarks and provide theoretical analysis explaining how the algorithms work.

## Practical use

Useful for understanding meta-learning approaches that avoid second-order derivatives, and the basic idea of using within-task training outcomes to improve a shared initialization.

## Evidence and limitations

The abstract gives no specific benchmark scores, computational costs, or theoretical conditions. Tasks come from a fixed distribution, so claims of rapid adaptation to arbitrary out-of-distribution tasks cannot be made.

[Source](https://openai.com/index/on-first-order-meta-learning-algorithms)
