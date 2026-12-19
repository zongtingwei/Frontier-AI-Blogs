# Reptile: A scalable meta-learning algorithm

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-03-07

The post introduces Reptile, a simple meta-learning algorithm that repeatedly samples tasks, runs stochastic gradient descent on each, and updates the initial parameters toward the final parameters learned on that task. Unlike MAML, it does not unroll the computation graph or compute second derivatives, only requiring black-box calls to optimizers like SGD or Adam, lowering compute and memory cost. Experiments show Reptile performs similarly to MAML on the Omniglot and Mini-ImageNet few-shot classification benchmarks and converges faster due to lower update variance.

## Practical use

Useful for understanding the principles of first-order meta-learning methods and their implementation differences. Official open-source code is available on GitHub: a TensorFlow implementation with Omniglot and Mini-ImageNet reproduction, plus a minimal PyTorch few-shot sine regression example for reproducing experiments or learning meta-learning programming.

## Evidence and limitations

Performance comparisons cover only the Omniglot and Mini-ImageNet few-shot classification benchmarks, not other tasks or larger datasets. The algorithm needs k>1 update steps to work—with k=1 it degenerates to joint training—and learns almost nothing on tasks where zero-shot learning is impossible. The blog's discussion of SGD generalization is presented as interpretive, and the description of Reptile's relation to first-order MAML was revised after reader feedback.

[Source](https://openai.com/index/reptile)
