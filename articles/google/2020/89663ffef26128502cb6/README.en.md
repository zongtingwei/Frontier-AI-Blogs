# Compressive Transformer and the PG-19 Long-Range Memory Benchmark

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-02-10

The blog introduces both the Compressive Transformer long-range memory model and PG-19, a book-level language-modelling benchmark. The model retains TransformerXL-style short-term activation memory, then uses a neural network guided by an auxiliary loss to compact older activations into retrievable compressed memory. PG-19 contains approximately 28,000 Project Gutenberg books published before 1919, with very little preprocessing. The official report describes then-state-of-the-art results on WikiText-103 and Enwik8 relative to published work without additional training data, with the largest gain on PG-19 long-context book text.

## Practical use

It supplies a dataset and compressed-memory baseline for long-context language modelling, alongside experiments on speech, rare words, and a reinforcement-learning memory task.

## Evidence and limitations

These advantages are computational modelling results on specific benchmarks. Although conditional continuations become more coherent, the model lacks real-world-grounded language understanding, and the work does not demonstrate lifelong reasoning across days or years.

[Source](https://deepmind.google/blog/a-new-model-and-dataset-for-long-range-memory)
