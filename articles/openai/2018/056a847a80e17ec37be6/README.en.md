# Reptile: A scalable meta-learning algorithm

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-07

The article introduces Reptile, a meta-learning algorithm that repeatedly samples tasks, performs multiple optimization steps on each, and shifts shared initial parameters toward the task-trained parameters, learning an initialization suited for few-shot adaptation. The algorithm requires neither unrolled optimization graphs nor second derivatives and is closely related to first-order MAML updates. The authors report performance comparable to MAML on Omniglot and Mini-ImageNet few-shot classification, with faster convergence due to lower update variance.

## Practical use

Offers a simple-to-implement few-shot learning baseline; with public implementations, one can study relationships between within-task update steps, gradient combinations, and initialization generalization.

## Evidence and limitations

Evidence comes mainly from the few-shot classification benchmarks and examples in the paper, and does not guarantee universal superiority over MAML across tasks. A single task update is equivalent to joint training and does not yield the meta-learning effects of multi-step updates described in the paper.

[Source](https://openai.com/index/reptile)
