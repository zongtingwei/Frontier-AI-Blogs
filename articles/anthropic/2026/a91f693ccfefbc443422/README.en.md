# Diluting poisoned fine-tuning data can strengthen its effect

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

In experiments on small open-weight models and an MNIST network using constructed datasets, the researchers found that poisoned samples with little effect on their own can combine with clean samples, similar in task and format but lacking trigger features, into a stronger conditional backdoor. The authors call this homeopathic learning and use regularized regression to explain it: control data may lead the model to associate the target feature with the trigger instead of the training task. They suggest training data should be audited in the context of the mixture it appears in.

## Practical use

It offers a research reference for data auditing, model distillation, and safe fine-tuning, especially for checking whether similar data subsets produce conditional behavior due to prompt differences.

## Evidence and limitations

The experiments did not study production training pipelines, so the findings do not show that all clean data amplifies poisoning, and the regression model is an explanatory simplification. A minor Claude behavior issue noted in the article was not confirmed to be caused by this mechanism.

[Source](https://alignment.anthropic.com/2026/homeopathic-learning)
