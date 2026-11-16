# TF-Replicator: A Distributed Machine Learning Library for Researchers

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-07

The blog introduces TF-Replicator as it existed at the time: input and step functions resembling single-device TensorFlow code scale models across GPUs and Cloud TPUs, an optimizer wrapper accumulates gradients across devices, and all_reduce and broadcast support more general communication. Its implementation uses in-graph replication, independently constructing each device subgraph with communication placeholders and then connecting cross-device computation through graph rewriting. The programming model had been open sourced within tf.distribute.Strategy; an official example states that BigGAN trained with batches of 2048 on up to 512 TPUv3 cores.

## Practical use

It explains abstractions for research-oriented distributed-training APIs, cross-device gradient and general communication design, and placeholder-based graph rewriting for in-graph replication when graph construction is not thread-safe.

## Evidence and limitations

This was a DeepMind engineering report of its time; hardware scale and BigGAN usage are official examples, with no systematic performance comparison against other distributed frameworks. The API integration statement is historically situated and does not establish that the original library remains independently maintained or directly usable today.

[Source](https://deepmind.google/blog/tf-replicator-distributed-machine-learning-for-researchers)
